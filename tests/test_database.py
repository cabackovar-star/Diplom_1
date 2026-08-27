from praktikum.database import Database

class TestDatabase:
    def test_database_initialization(self):
        db = Database()
        buns = db.available_buns()
        ingredients = db.available_ingredients()
        
        assert len(buns) == 3
        assert len(ingredients) == 6
        assert buns[0].get_name() == "black bun"
        assert ingredients[0].get_name() == "hot sauce"