// Inspect, sample and export simulator recordings for the Subjective page.
// Record with:  xcrun simctl io booted recordVideo --codec=h264 raw.mp4  (Ctrl-C to stop)
// Build once:   swiftc -O -suppress-warnings -o /tmp/clip tools/clip.swift
// The clips on the page were cut with:
//   clip export swipe-raw.mp4 assets/media/subjective-clip-swipe.mp4 "1.3:3.3,5.3:1.7,11.6:2.2" 660
//   clip export dial-raw.mp4  assets/media/subjective-clip-dial.mp4  "1.5:4.3,12.8:1.8" 660
//   clip export walk-raw.mp4  assets/media/subjective-clip-onboarding.mp4 "3.0:4.8" 660
//   clip export empty-raw.mp4 assets/media/subjective-clip-empty-state.mp4 "11.47:6.03" 660
// The walk is one cycle of the girl_walking Lottie (144 frames at 29.97 fps),
// so the clip loops without a seam; any start works once onboarding has settled.
// The empty state is one cycle of the head Lottie (186 frames, about 6 s); the
// cut points were picked by matching frames, so the breathing circle lines up too.
//   swift clip.swift info   <in.mp4>
//   swift clip.swift frames <in.mp4> <outdir> <every-seconds>
//   swift clip.swift export <in.mp4> <out.mp4> <start:dur,start:dur> <width>
import AVFoundation
import AppKit

let args = CommandLine.arguments
func fail(_ s: String) -> Never { FileHandle.standardError.write((s + "\n").data(using: .utf8)!); exit(1) }
guard args.count >= 3 else { fail("usage: info|frames|export ...") }
let asset = AVURLAsset(url: URL(fileURLWithPath: args[2]))
let sem = DispatchSemaphore(value: 0)

func track() async throws -> AVAssetTrack {
    guard let t = try await asset.loadTracks(withMediaType: .video).first else { fail("no video track") }
    return t
}

Task {
    do {
        let t = try await track()
        let size = try await t.load(.naturalSize)
        let dur = try await asset.load(.duration).seconds
        let fps = try await t.load(.nominalFrameRate)
        switch args[1] {
        case "info":
            print(String(format: "%.2fs %dx%d %.1ffps", dur, Int(size.width), Int(size.height), fps))
        case "frames":
            let out = args[3], step = Double(args[4])!
            let gen = AVAssetImageGenerator(asset: asset)
            gen.requestedTimeToleranceBefore = .zero; gen.requestedTimeToleranceAfter = .zero
            gen.maximumSize = CGSize(width: 300, height: 0)
            var s = 0.0
            while s < dur {
                let (img, _) = try await gen.image(at: CMTime(seconds: s, preferredTimescale: 600))
                let rep = NSBitmapImageRep(cgImage: img)
                try rep.representation(using: .jpeg, properties: [:])!
                    .write(to: URL(fileURLWithPath: String(format: "%@/f%05.2f.jpg", out, s)))
                s += step
            }
        case "export":
            // args[4] is a list of source ranges, "start:duration,start:duration",
            // joined back to back.
            let outURL = URL(fileURLWithPath: args[3])
            let w = Double(args[5])!
            let scale = w / Double(size.width)
            let h = (Double(size.height) * scale / 2).rounded() * 2
            let mix = AVMutableComposition()
            let mt = mix.addMutableTrack(withMediaType: .video, preferredTrackID: kCMPersistentTrackID_Invalid)!
            var cursor = CMTime.zero
            for part in args[4].split(separator: ",") {
                let p = part.split(separator: ":").map { Double($0)! }
                let r = CMTimeRange(start: CMTime(seconds: p[0], preferredTimescale: 600),
                                    duration: CMTime(seconds: p[1], preferredTimescale: 600))
                try mt.insertTimeRange(r, of: t, at: cursor)
                cursor = cursor + r.duration
            }
            let comp = AVMutableVideoComposition()
            comp.renderSize = CGSize(width: w, height: h)
            comp.frameDuration = CMTime(value: 1, timescale: 30)
            let ins = AVMutableVideoCompositionInstruction()
            ins.timeRange = CMTimeRange(start: .zero, duration: cursor)
            comp.instructions = [ins]
            let liFix = AVMutableVideoCompositionLayerInstruction(assetTrack: mt)
            liFix.setTransform(CGAffineTransform(scaleX: scale, y: scale), at: .zero)
            ins.layerInstructions = [liFix]
            guard let ex = AVAssetExportSession(asset: mix, presetName: AVAssetExportPresetHighestQuality) else { fail("no export session") }
            ex.videoComposition = comp
            ex.shouldOptimizeForNetworkUse = true
            try? FileManager.default.removeItem(at: outURL)
            try await ex.export(to: outURL, as: .mp4)
            print("wrote", outURL.path, Int(w), "x", Int(h))
        default: fail("unknown command")
        }
    } catch { fail("error: \(error)") }
    sem.signal()
}
sem.wait()
