import warnings

# Пользовательский класс исключения
class AgeError(Exception):
    pass

def check_driving_eligibility():
    print("--- Welcome to AutoSchool ---")
    try:
        age = int(input("Please enter your age: "))
        
        if age >= 18:
            print("Dostup razrewen: You can drive a car.")
        elif age == 16:
            warnings.warn("Vam mojno polucit prava na moped", UserWarning)
            print("Dostup razrewen: You can drive a moped.")
        elif age == 15:
            print("Dostup razrewen: You can ride a bicycle.")
        elif age == 12:
            print("Dostup razrewen: You can ride a scooter.")
        elif age < 12:
            raise AgeError("Vali otsuda, pridi koqda virostiw")
        else:
            # Для возрастов, не попадающих в категории (например, 13, 14, 17)
            print("Dostup razrewen: Follow general safety rules.")
            
    except ValueError:
        print("Error: Please enter a valid number for age.")
    except AgeError as e:
        print(f"AgeError: {e}")

if __name__ == "__main__":
    check_driving_eligibility()
