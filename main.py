import json
import os
import sys
import datetime

# --- SAFETY CHECK: LIBRARY IMPORT ---
try:
    from textblob import TextBlob
except ImportError:
    print("\n[CRITICAL ERROR] Missing Library!")
    print("You need to install 'textblob' to run this.")
    print(">> Please run this command: pip install textblob")
    input("\nPress Enter to exit...")
    sys.exit()

# I am storing the data in this file
FILENAME = "sentiment_records.json"

# Class to handle the analysis part
class SentimentWorker:
    def __init__(self):
        pass

    def get_score(self, text_input):
        # Using the library to get sentiment
        blob = TextBlob(text_input)
        
        # Getting the numbers
        p_score = blob.sentiment.polarity
        s_score = blob.sentiment.subjectivity
        
        # Logic to decide if it is good or bad
        # 0.05 is the threshold I picked
        label = "Neutral"
        
        if p_score > 0.05:
            label = "Positive"
        elif p_score < -0.05:
            label = "Negative"
            
        # preparing the result dictionary
        result = {
            "tag": label,
            "pol": round(p_score, 2),
            "subj": round(s_score, 2)
        }
        return result

    def get_stats(self, all_data):
        # check if empty
        if len(all_data) == 0:
            return None
            
        count = len(all_data)
        
        # Manually counting the totals
        total_polarity = 0
        p_count = 0
        n_count = 0
        neu_count = 0
        
        for x in all_data:
            # Add to total for average calculation later
            total_polarity = total_polarity + x['pol']
            
            # Check the tag
            if x['tag'] == "Positive":
                p_count = p_count + 1
            elif x['tag'] == "Negative":
                n_count = n_count + 1
            else:
                neu_count = neu_count + 1
                
        # calculating the average
        final_avg = total_polarity / count
        
        stats = {
            "total_count": count,
            "avg": round(final_avg, 2),
            "pos": p_count,
            "neg": n_count,
            "neu": neu_count
        }
        return stats

# Class to handle file operations
class DatabaseHandler:
    def __init__(self):
        # If file is missing, make a new one
        if os.path.exists(FILENAME) == False:
            self.save_to_file([])

    def load_from_file(self):
        try:
            f = open(FILENAME, 'r')
            data = json.load(f)
            f.close()
            return data
        except:
            return []

    def save_to_file(self, data_list):
        try:
            f = open(FILENAME, 'w')
            json.dump(data_list, f, indent=4)
            f.close()
        except IOError as e:
            print(f"Error saving file: {e}")

    def insert_data(self, txt, analysis_res):
        # get current list
        curr = self.load_from_file()
        
        # Auto increment ID logic
        next_id = 1
        if len(curr) > 0:
            last_item = curr[-1]
            next_id = last_item['id'] + 1
            
        obj = {
            "id": next_id,
            "content": txt,
            "tag": analysis_res['tag'],
            "pol": analysis_res['pol'],
            "subj": analysis_res['subj'],
            "date": str(datetime.datetime.now())
        }
        
        curr.append(obj)
        self.save_to_file(curr)

    def fetch_all(self):
        return self.load_from_file()

    def update_item(self, uid, n_text, n_res):
        lst = self.load_from_file()
        flag = False
        
        for i in range(len(lst)):
            item = lst[i]
            if item['id'] == uid:
                # Update fields
                item['content'] = n_text
                item['tag'] = n_res['tag']
                item['pol'] = n_res['pol']
                item['subj'] = n_res['subj']
                flag = True
                break
        
        if flag == True:
            self.save_to_file(lst)
            return True
        else:
            return False

    def delete_item(self, uid):
        lst = self.load_from_file()
        new_lst = []
        is_deleted = False
        
        for item in lst:
            if item['id'] == uid:
                is_deleted = True
                # do not append this one
            else:
                new_lst.append(item)
                
        if is_deleted == True:
            self.save_to_file(new_lst)
            return True
        return False

# Main App Class
class AppRunner:
    def __init__(self):
        self.worker = SentimentWorker()
        self.db = DatabaseHandler()

    def run_menu(self):
        loop = True
        while loop:
            print("\n" + "*"*30)
            print(" MY SENTIMENT ANALYSIS TOOL ")
            print("*"*30)
            print("1. Analyze a Sentence")
            print("2. View History")
            print("3. View Statistics")
            print("4. Edit an Entry")
            print("5. Delete an Entry")
            print("6. Import Text File (Batch)")
            print("7. Quit")
            
            try:
                choice = input("\nPlease select (1-7): ")
            except EOFError:
                # This prevents crashes in some non-interactive terminals
                print("Error reading input. Exiting.")
                break
            
            if choice == '1':
                self.handle_analysis()
            elif choice == '2':
                self.handle_view()
            elif choice == '3':
                self.handle_stats()
            elif choice == '4':
                self.handle_edit()
            elif choice == '5':
                self.handle_delete()
            elif choice == '6':
                self.handle_batch()
            elif choice == '7':
                print("Goodbye!")
                loop = False # Stops the loop safely
            else:
                print("Wrong choice, try again.")

    def handle_analysis(self):
        t = input("\nEnter text: ")
        if len(t) > 0:
            out = self.worker.get_score(t)
            self.db.insert_data(t, out)
            print(f"Detected: {out['tag']} (Polarity: {out['pol']})")
        else:
            print("Empty string not allowed.")

    def handle_view(self):
        data = self.db.fetch_all()
        print("\n--- Records ---")
        print("ID    | Type      | Text")
        print("-" * 30)
        for d in data:
            txt_preview = d['content']
            if len(txt_preview) > 25:
                txt_preview = txt_preview[:22] + "..."
            print(f"{d['id']:<5} | {d['tag']:<9} | {txt_preview}")

    def handle_stats(self):
        data = self.db.fetch_all()
        report = self.worker.get_stats(data)
        
        if report is not None:
            print("\n--- Analytics Report ---")
            print(f"Total processed: {report['total_count']}")
            print(f"Average Sentiment: {report['avg']}")
            print("Counts:")
            print(f" + Positive: {report['pos']}")
            print(f" - Negative: {report['neg']}")
            print(f" = Neutral:  {report['neu']}")
        else:
            print("Database is empty.")

    def handle_edit(self):
        try:
            target_id = int(input("\nEnter ID to edit: "))
            new_t = input("Enter new text: ")
            
            if len(new_t) > 0:
                new_analysis = self.worker.get_score(new_t)
                res = self.db.update_item(target_id, new_t, new_analysis)
                if res == True:
                    print("Update Success.")
                else:
                    print("ID not found.")
        except ValueError:
            print("Please type a number.")

    def handle_delete(self):
        try:
            target_id = int(input("\nEnter ID to delete: "))
            res = self.db.delete_item(target_id)
            if res == True:
                print("Deleted Successfully.")
            else:
                print("ID not found in DB.")
        except ValueError:
            print("Please type a number.")

    def handle_batch(self):
        fname = input("\nEnter filename (e.g. data.txt): ")
        if os.path.exists(fname):
            try:
                f = open(fname, 'r')
                lines = f.readlines()
                f.close()
                
                counter = 0
                for line in lines:
                    clean_line = line.strip()
                    if len(clean_line) > 0:
                        ans = self.worker.get_score(clean_line)
                        self.db.insert_data(clean_line, ans)
                        print(f"Added: {ans['tag']}")
                        counter = counter + 1
                print(f"Batch Done. {counter} items processed.")
            except Exception as e:
                print(f"Error reading file: {e}")
        else:
            print("File not found.")

if __name__ == "__main__":
    try:
        app = AppRunner()
        app.run_menu()
    except KeyboardInterrupt:
        print("\nExiting.")
    except Exception as e:
        # Catch any unexpected crash and show it
        print(f"\n[CRASH] An unexpected error occurred: {e}")
    finally:
        # This keeps the window open even after a crash or exit
        input("\nPress Enter to close window...")