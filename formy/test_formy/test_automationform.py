from class_formy.automation_form import Automationfrom
import pytest

@pytest.mark.parametrize (
    "address, street_address, street_address2, city, state, zipcode, country",
    [
    ("Lakeside Road, Pokhara, Nepal", "Lakeside Road", "Flat 2", "Pokhara", "Gandaki", "33700", "Nepal"),
    ("Durbar Marg, Kathmandu, Nepal", "Durbar Marg", "", "Kathmandu", "Bagmati", "44600", "Nepal"),
    ("15 Beacon St, Boston, MA, USA", "15 Beacon St", "Apt 4", "Boston", "MA", "02108", "USA"),
])



def test_automation(driver,address, street_address, street_address2, city, state, zipcode, country):
    driver.get("https://formy-project.herokuapp.com/autocomplete")
    form = Automationfrom(driver)
    form.form_info(address, street_address, street_address2, city, state, zipcode, country)
    