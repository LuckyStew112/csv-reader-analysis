import pytest
from reports import calculate_median_coffee

def test_calculate_median_coffee_success():
    """Проверка корректного расчета медианы и сортировки по убыванию."""
    test_data = [
        {'student': 'Иван', 'coffee_spent': '100'},
        {'student': 'Иван', 'coffee_spent': '200'},
        {'student': 'Иван', 'coffee_spent': '300'},  # Медиана 200
        {'student': 'Мария', 'coffee_spent': '500'}, # Медиана 500
        {'student': 'Дарья', 'coffee_spent': '150'},
        {'student': 'Дарья', 'coffee_spent': '250'}, # Медиана 200
    ]
    
    report_data, headers = calculate_median_coffee(test_data)
    
   
    assert headers == ["Студент", "Медиана трат на кофе"]
    
  
    assert report_data[0] == ["Мария", 500.0]
    

    ivan_result = next(item for item in report_data if item[0] == "Иван")
    assert ivan_result[1] == 200.0

def test_calculate_median_coffee_invalid_data():
    """Проверка устойчивости к некорректным данным (буквы, пустые поля)."""
    test_data = [
        {'student': 'Борис', 'coffee_spent': '400'},
        {'student': 'Борис', 'coffee_spent': 'not_a_number'}, 
        {'wrong_column': 'Ошибка', 'coffee_spent': '100'},     
    ]
    
    report_data, _ = calculate_median_coffee(test_data)
    
   
    assert len(report_data) == 1
    assert report_data[0] == ["Борис", 400.0]

def test_calculate_median_coffee_empty():
    
    report_data, _ = calculate_median_coffee([])
    assert report_data == []

@pytest.mark.parametrize("input_list, expected_median", [
    (['100', '200'], 150.0),      
    (['100', '200', '500'], 200.0) 
])
def test_median_math(input_list, expected_median):
    """Параметризованный тест для разных математических случаев медианы."""
    data = [{'student': 'Test', 'coffee_spent': val} for val in input_list]
    report_data, _ = calculate_median_coffee(data)
    assert report_data[0][1] == expected_median