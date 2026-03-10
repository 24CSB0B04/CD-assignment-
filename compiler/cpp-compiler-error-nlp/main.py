from parser import get_structured_error
from ml_explainer import explain_error_ml

cpp_file = "test.cpp"

error_obj = get_structured_error(cpp_file)

if error_obj is None:
    print("\n✅ Compilation Successful")
    print("Your program compiled without errors.\n")
else:
    explanation_data = explain_error_ml(error_obj["error_message"])

    print("\n" + "="*60)
    print("🚫 COMPILER ERROR DETECTED")
    print("="*60)

    print(f"\n📄 File      : {error_obj['file']}")
    print(f"📍 Line      : {error_obj['line']}")
    print(f"⚠️  Error     : {error_obj['error_message']}")

    print("\n" + "-"*60)
    print("🧠 What This Means")
    print("-"*60)
    print(explanation_data["meaning"])

    print("\n" + "-"*60)
    print("🛠 How To Fix It")
    print("-"*60)
    print(explanation_data["fix"])

    print("\n" + "="*60 + "\n")