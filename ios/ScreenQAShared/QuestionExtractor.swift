import Foundation

public enum QuestionExtractor {
    static let ruWords: [String] = [
        "кто", "что", "какой", "какая", "какие", "каков", "где", "когда",
        "почему", "зачем", "как", "сколько", "чем", "кому", "чь", "чего",
    ]
    static let enWords: [String] = [
        "who", "what", "which", "where", "when", "why", "how", "how many", "how much",
    ]

    public static func extract(from text: String, lang: String = "ru") -> [String] {
        let sentences = split(text: text)
        let qs = sentences.filter { looksLikeQuestion($0, lang: lang) }.map { normalize($0) }
        var seen = Set<String>()
        var uniq: [String] = []
        for q in qs where !seen.contains(q) {
            uniq.append(q)
            seen.insert(q)
        }
        return uniq
    }

    private static func normalize(_ s: String) -> String {
        s.replacingOccurrences(of: "\\s+", with: " ", options: .regularExpression).trimmingCharacters(in: .whitespacesAndNewlines)
    }

    private static func split(text: String) -> [String] {
        let pattern = "(?<=[\\?\\.!])\\s+|\\n+"
        let parts = text.components(separatedBy: try! NSRegularExpression(pattern: pattern, options: [])).filter { !$0.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty }
        return parts
    }

    private static func looksLikeQuestion(_ s: String, lang: String) -> Bool {
        let st = s.trimmingCharacters(in: .whitespacesAndNewlines)
        if st.contains("?") { return true }
        guard let first = st.split(separator: " ").first?.lowercased() else { return false }
        let words = (lang == "en") ? enWords : ruWords
        if words.contains(first) { return true }
        for w in words {
            if st.lowercased().hasPrefix(w + " ") { return true }
        }
        return false
    }
} 