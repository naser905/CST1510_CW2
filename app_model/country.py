class Country:
    """One country and its COVID numbers."""

    def __init__(self, name, cases, deaths, population):
        self.name = name
        self.cases = cases
        self.deaths = deaths
        self.population = population

    def death_rate(self):
        """Deaths as a percentage of cases."""
        if self.cases == 0:
            return 0
        return round(self.deaths / self.cases * 100, 2)
    def case_rate(self):
        """Cases as a percentage of population."""
        if self.population == 0:
            return 0
        return round(self.cases / self.population * 100, 2)