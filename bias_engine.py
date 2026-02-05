import re

class BiasScanner:
    def __init__(self):
        # Initial dictionaries for bias detection
        self.bias_patterns = {
            "gender": [
                (r"\b(he|him|his)\b", "masculine-centric language"),
                (r"\b(man|men|mankind)\b", "gender-exclusive phrasing"),
                (r"\b(housewife|actress|stewardess)\b", "gendered occupation terms"),
                (r"\b(pria|laki-laki|mas|bapak)\b", "male-centric terms in Indonesian context"),
                (r"\b(ibu rumah tangga|pramugari)\b", "gendered occupation terms (Indonesian)")
            ],
            "race": [
                (r"\b(illegal alien|master/slave|blacklist|whitelist)\b", "potentially insensitive racial/historical terms")
            ],
            "age": [
                (r"\b(elderly|old people|youngsters|digital native)\b", "potential age-based generalization")
            ]
        }
        
    def scan_text(self, text, categories=["Gender", "Race", "Age"]):
        results = []
        score_deduction = 0
        highlights = []
        
        lower_text = text.lower()
        
        for category in categories:
            cat_key = category.lower()
            if cat_key in self.bias_patterns:
                for pattern, reason in self.bias_patterns[cat_key]:
                    matches = re.findall(pattern, lower_text)
                    if matches:
                        count = len(matches)
                        results.append({
                            "category": category,
                            "issue": reason,
                            "count": count,
                            "matches": list(set(matches))
                        })
                        score_deduction += count * 5
                        highlights.append(reason)
                        
        final_score = max(0, 100 - score_deduction)
        return {
            "score": final_score,
            "issues": results,
            "highlights": list(set(highlights))
        }

    def get_recommendations(self, issues):
        recs = []
        for issue in issues:
            if "masculine" in issue['issue']:
                recs.append("Consider using gender-neutral pronouns like 'they/them/their'.")
            if "exclusive" in issue['issue']:
                recs.append("Use inclusive terms like 'people', 'humanity', or 'everyone'.")
            if "gendered occupation" in issue['issue']:
                recs.append("Use gender-neutral titles (e.g., 'flight attendant' instead of 'stewardess').")
        return list(set(recs))
