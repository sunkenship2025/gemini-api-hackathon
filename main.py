from config import verify_api_keys
from reconstruct import reconstruct
from searcher import search
from reporter import generate_report, save_report

def main():
    credentials = verify_api_keys()
    masked = ", ".join(
        f"{name}=***{value[-4:]}" if len(value) >= 4 else f"{name}=***{value}"
        for name, value in credentials.items()
    )
    print(f"✅ API credentials verified ({masked})\n")

    fragment = input("Enter the old/fragmented text:\n> ")
    print("\n--- Reconstructing text using Gemini ---\n")
    reconstructed = reconstruct(fragment)

    print("\n--- Getting contextual web links ---\n")
    links = search(reconstructed)

    report_text = generate_report(fragment, reconstructed, links)
    print("\n" + report_text)
    save_report(report_text, "reconstruction_report.txt")

if __name__ == "__main__":
    main()
