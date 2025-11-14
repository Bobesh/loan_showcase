import yaml

from models import EnrichedLoanApplication


def load_rules():
    with open("rules.yaml", "r") as f:
        return yaml.safe_load(f)["rules"]

def validate_application(app: EnrichedLoanApplication) -> tuple[bool, str]:
    rules = load_rules()

    if app.credit < rules["credit_rules"]["min_credit"]:
        return False, "Credit score too low"

    yearly_incomes = [inc.income_eur for inc in app.incomes]
    if any(v < rules["income_rule"]["EUR_min_income_per_year"] for v in yearly_incomes):
        return False, "Yearly income too low"

    avg_income = sum(yearly_incomes) / len(yearly_incomes)
    if avg_income < rules["income_rule"]["EUR_min_average_per_year"]:
        return False, "Average income too low"

    if app.former_prisoner != rules["client_rules"]["former_prisoner"]:
        return False, "Former prisoner disqualified"

    return True, "Valid"
