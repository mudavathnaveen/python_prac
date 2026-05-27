import pandas as pd
import os
import time

# =============================================================================
# GROUP-12: STUDENT RESULT ANALYZER (FILE-BASED SYSTEM)
# This code ONLY processes external CSV files. No hardcoded data included.
# =============================================================================

def calculate_grade(percentage):
    """Logic to determine grade based on percentage."""
    if percentage >= 90: return 'A+'
    elif percentage >= 80: return 'A'
    elif percentage >= 70: return 'B'
    elif percentage >= 60: return 'C'
    elif percentage >= 50: return 'D'
    else: return 'Fail'

def get_processed_data(file_path):
    """
    Connects to the CSV file and performs calculations.
    Returns None if file is missing.
    """
    if not os.path.exists(file_path):
        print(f"\n[Critical Error] File '{file_path}' not found!")
        print("Please ensure the CSV file is in the same folder as this script.")
        return None

    try:
        # Step 1: Read the external CSV
        df = pd.read_csv(file_path)
        
        # Step 2: Define subject columns (Must match your CSV headers)
        subjects = ['Maths', 'Science', 'English']
        
        # Step 3: Perform Calculations
        df['Total'] = df[subjects].sum(axis=1)
        df['Percentage'] = (df['Total'] / (len(subjects) * 100)) * 100
        df['Grade'] = df['Percentage'].apply(calculate_grade)
        
        return df
    except Exception as e:
        print(f"\n[Data Error] Could not process the CSV: {e}")
        return None

def main_menu():
    # Very important point of code because here we are connecting csv file to code
    filename = "student_marks.csv"
    # Here the we have given data in the form of csv file to the code to process it 
    
    while True:
        print("\n" + "="*50)
        print("      GROUP-12: CSV DATA ANALYZER SYSTEM")
        print("="*50)
        print("1. Load CSV & View Result Table")
        print("2. Analyze Performance (Topper & Stats)")
        print("3. Search for a Student")
        print("4. Export Analysis to New CSV")
        print("5. Exit Program")
        print("-" * 50)
        
        choice = input("Select an option (1-5): ")

        # Fetch data from file for every operation
        df = get_processed_data(filename)
        
        # If file is missing, don't proceed except for option 5
        if df is None and choice != '5':
            input("\nFix the file issue and press Enter to try again...")
            continue

        if choice == '1':
            print("\n--- STUDENT MARKSHEET TABLE ---")
            # Displaying specific columns for a clean look
            print(df[['Roll_No', 'Name', 'Total', 'Percentage', 'Grade']].to_string(index=False))

        elif choice == '2':
            class_avg = df['Percentage'].mean()
            topper = df.loc[df['Total'].idxmax()]
            pass_count = len(df[df['Grade'] != 'Fail'])
            
            print("\n" + "»"*15 + " PERFORMANCE SUMMARY " + "«"*15)
            print(f"Total Records Processed : {len(df)}")
            print(f"Overall Class Average   : {class_avg:.2f}%")
            print(f"Students Passed         : {pass_count}")
            print(f"Students Failed         : {len(df) - pass_count}")
            print("-" * 45)
            print(f"TOPPER: {topper['Name']} | Marks: {topper['Total']} | Grade: {topper['Grade']}")
            print("»"*51)

        elif choice == '3':
            try:
                roll = int(input("\nEnter Roll Number to search: "))
                search_res = df[df['Roll_No'] == roll]
                if not search_res.empty:
                    print("\nResult Found:")
                    print(search_res.to_string(index=False))
                else:
                    print(f"\n[System] No record found for Roll No: {roll}")
            except ValueError:
                print("[Error] Please enter a valid numeric Roll Number.")

        elif choice == '4':
            df.to_csv("analyzed_report.csv", index=False)
            print("\n[Success] Analysis exported to 'analyzed_report.csv'")

        elif choice == '5':
            print("\nSystem Closing. Goodbye!")
            break
        
        else:
            print("\n[Invalid] Please select a valid menu option.")

        time.sleep(1)

if __name__ == "__main__":
    main_menu()