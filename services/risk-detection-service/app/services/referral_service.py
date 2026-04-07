class ReferralService:
    def get_referral(self, severity: str) -> str:
        if severity == "high":
            return "Lien he khan cap va chuyen tu van vien"
        if severity == "medium":
            return "De xuat gap chuyen vien ho tro"
        return "Huong dan tai lieu tu ho tro"
