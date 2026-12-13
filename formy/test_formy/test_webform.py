from class_formy.complete_web_form import CompleteForm


def test_webform(driver):
    driver.get("https://formy-project.herokuapp.com/form")
    form = CompleteForm(driver)
    form.first_name("Asim")
    form.second_name("thapa")
    form.job_title("QA")
    form.high_school()
    form.click_dropdown()
    form.date("20/20/2001")
    form.submit()
    assert "thanks" in driver.current_url,"Submission failed"
    print("Sumitted sucessfully")

