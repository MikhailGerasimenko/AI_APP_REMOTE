import Foundation

public struct OpenAIClient {
    public var apiKeyProvider: () -> String?
    public var model: String

    public init(model: String = "gpt-4o-mini", apiKeyProvider: @escaping () -> String? = { SharedStore.shared.getOpenAIKey() }) {
        self.model = model
        self.apiKeyProvider = apiKeyProvider
    }

    struct ChatMessage: Codable { let role: String; let content: String }
    struct ChatRequest: Codable { let model: String; let messages: [ChatMessage] }
    struct Choice: Codable { let index: Int; let message: ChatMessage }
    struct ChatResponse: Codable { let choices: [Choice] }

    public func answerBatch(questions: [String], lang: String = "ru") async throws -> [String] {
        guard let key = apiKeyProvider(), !key.isEmpty else { return [] }
        if questions.isEmpty { return [] }
        let system = "Ты кратко и точно отвечаешь на вопросы пользователя на заданном языке. Отвечай на языке: " + (lang == "ru" ? "русский" : "english") + "."
        let user = questions.enumerated().map { "Q\($0.offset + 1): \($0.element)" }.joined(separator: "\n")
        let req = ChatRequest(model: model, messages: [ChatMessage(role: "system", content: system), ChatMessage(role: "user", content: user)])

        var urlReq = URLRequest(url: URL(string: "https://api.openai.com/v1/chat/completions")!)
        urlReq.httpMethod = "POST"
        urlReq.addValue("Bearer \(key)", forHTTPHeaderField: "Authorization")
        urlReq.addValue("application/json", forHTTPHeaderField: "Content-Type")
        urlReq.httpBody = try JSONEncoder().encode(req)

        let (data, _) = try await URLSession.shared.data(for: urlReq)
        let resp = try JSONDecoder().decode(ChatResponse.self, from: data)
        let text = resp.choices.first?.message.content ?? ""
        var answers: [String] = []
        for line in text.split(separator: "\n").map({ String($0).trimmingCharacters(in: .whitespacesAndNewlines) }) where !line.isEmpty {
            var l = line
            l = l.trimmingCharacters(in: CharacterSet(charactersIn: "-• "))
            if let idx = l.prefix(3).firstIndex(of: ":") { l = String(l[l.index(after: idx)...]).trimmingCharacters(in: .whitespaces) }
            answers.append(l)
        }
        if answers.count < questions.count {
            return Array(repeating: text.trimmingCharacters(in: .whitespacesAndNewlines), count: questions.count)
        }
        return Array(answers.prefix(questions.count))
    }
} 