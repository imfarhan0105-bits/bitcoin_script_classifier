
import sys
import argparse
from classifier.utils import hex_to_bytes, extract_outputs_from_tx
from classifier.detector import identify_script
from classifier.explain import get_explanation

def print_analysis(index, script_bytes):
    script_hex = script_bytes.hex()
    script_type = identify_script(script_bytes)
    explanation = get_explanation(script_type)

    print(f"Script #{index}")
    print(f"Raw Hex: {script_hex}")
    print(f"Type: {script_type}")
    print("Explanation:")
    print(f"- {explanation['description']}")
    print("Spending Conditions:")
    print(f"- {explanation['spending_conditions']}")
    print("Properties:")
    for prop in explanation['properties']:
        print(f"- {prop}")
    print("-" * 40)

def main():
    parser = argparse.ArgumentParser(
        description="Bitcoin Script Classifier & Analyzer",
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--script", help="Hex encoded scriptPubKey to analyze")
    group.add_argument("--tx", help="Raw hex encoded Bitcoin transaction to extract and analyze scripts from")

    args = parser.parse_args()

    try:
        if args.script:
            script_bytes = hex_to_bytes(args.script)
            print_analysis(0, script_bytes)
        
        elif args.tx:
            tx_bytes = hex_to_bytes(args.tx)
            scripts = extract_outputs_from_tx(tx_bytes)
            
            if not scripts:
                print("No output scripts found in the transaction.")
                return

            print(f"Found {len(scripts)} output(s) in transaction.\n")
            for i, script in enumerate(scripts):
                print_analysis(i, script)

    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
