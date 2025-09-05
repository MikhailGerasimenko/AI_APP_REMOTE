import ReplayKit
import Vision
import UIKit

final class TextRecognizer {
    private let request: VNRecognizeTextRequest

    init() {
        request = VNRecognizeTextRequest()
        request.recognitionLevel = .accurate
        request.usesLanguageCorrection = true
        request.recognitionLanguages = ["ru-RU", "en-US"]
    }

    func recognize(image: CGImage) throws -> String {
        let handler = VNImageRequestHandler(cgImage: image, options: [:])
        try handler.perform([request])
        let texts: [String] = request.results?.compactMap { $0.topCandidates(1).first?.string } ?? []
        return texts.joined(separator: "\n")
    }
}

class SampleHandler: RPBroadcastSampleHandler {
    private let recognizer = TextRecognizer()
    private var lastProcessTime: TimeInterval = 0
    private let processInterval: TimeInterval = 5.0 // каждые 5 секунд

    override func broadcastStarted(withSetupInfo setupInfo: [String : NSObject]?) {
        // Старт
    }

    override func broadcastPaused() {
        // Пауза
    }

    override func broadcastResumed() {
        // Продолжение
    }

    override func broadcastFinished() {
        // Завершение
    }

    override func processSampleBuffer(_ sampleBuffer: CMSampleBuffer, with sampleBufferType: RPSampleBufferType) {
        guard sampleBufferType == .video else { return }
        let now = CACurrentMediaTime()
        guard now - lastProcessTime >= processInterval else { return }
        lastProcessTime = now

        guard let pixelBuffer = CMSampleBufferGetImageBuffer(sampleBuffer) else { return }
        let ci = CIImage(cvPixelBuffer: pixelBuffer)
        let context = CIContext()
        guard let cg = context.createCGImage(ci, from: ci.extent) else { return }

        Task { [cg] in
            do {
                let text = try recognizer.recognize(image: cg)
                let qs = QuestionExtractor.extract(from: text, lang: "ru")
                guard !qs.isEmpty else { return }
                let client = OpenAIClient()
                let answers = try await client.answerBatch(questions: qs, lang: "ru")
                let pairs = zip(qs, answers).map { AnswerPair(question: $0.0, answer: $0.1) }
                SharedStore.shared.appendAnswers(pairs)
            } catch {
                // ignore в проде можно логировать в файл группы
            }
        }
    }
} 