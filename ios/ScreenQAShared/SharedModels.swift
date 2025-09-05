import Foundation

public struct AnswerPair: Codable, Equatable, Identifiable {
    public var id: UUID = UUID()
    public var question: String
    public var answer: String
    public var timestamp: Date

    public init(question: String, answer: String, timestamp: Date = .init()) {
        self.question = question
        self.answer = answer
        self.timestamp = timestamp
    }
}

public final class SharedStore {
    public static let shared = SharedStore()
    private let fm = FileManager.default

    private var containerURL: URL? {
        fm.containerURL(forSecurityApplicationGroupIdentifier: SharedConstants.appGroupId)
    }

    private var answersURL: URL? {
        containerURL?.appendingPathComponent(SharedConstants.sharedAnswersFile)
    }

    public func loadAnswers() -> [AnswerPair] {
        guard let url = answersURL, fm.fileExists(atPath: url.path) else { return [] }
        do {
            let data = try Data(contentsOf: url)
            let arr = try JSONDecoder().decode([AnswerPair].self, from: data)
            return arr
        } catch {
            return []
        }
    }

    public func saveAnswers(_ items: [AnswerPair]) {
        guard let url = answersURL else { return }
        do {
            let data = try JSONEncoder().encode(items)
            try data.write(to: url, options: [.atomic])
        } catch {
            // ignore
        }
    }

    public func appendAnswers(_ newItems: [AnswerPair]) {
        var current = loadAnswers()
        current.append(contentsOf: newItems)
        saveAnswers(current)
    }

    public func setOpenAIKey(_ key: String) {
        let ud = UserDefaults(suiteName: SharedConstants.appGroupId)
        ud?.set(key, forKey: SharedConstants.sharedKeyOpenAI)
    }

    public func getOpenAIKey() -> String? {
        let ud = UserDefaults(suiteName: SharedConstants.appGroupId)
        return ud?.string(forKey: SharedConstants.sharedKeyOpenAI)
    }
} 