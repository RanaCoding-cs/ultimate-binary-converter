import os

# ⚙️ ডেভলপার মেটাডেটা (এখানে আপনার নিজের তথ্য বসিয়ে দিন)
DEVELOPER_NAME = "Your Name"  # <--- এখানে আপনার নাম লিখুন
REPO_NAME = "ultimate-binary-converter"
VERSION = "v3.0.0-Pro-Max"
GITHUB_URL = "https://github.com/yourusername/ultimate-binary-converter" # <--- আপনার গিটহাব লিংক

# ANSI কালার কোডসমূহ
GREEN = '\033[92m'
CYAN = '\033[96m'
YELLOW = '\033[93m'
RED = '\033[91m'
MAGENTA = '\033[95m'
BLUE = '\033[94m'
BOLD = '\033[1m'
RESET = '\033[0m'

# উইন্ডোজ টার্মিনালে কালার সাপোর্ট নিশ্চিত করার জন্য
if os.name == 'nt':
    os.system('')

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    banner = f"""{CYAN}{BOLD}
 ____________________________________________________
|                                                    |
|   ██████╗ ██╗███╗   ██╗ █████╗ ██████╗ ██╗   ██╗   |
|   ██╔══██╗██║████╗  ██║██╔══██╗██╔══██╗╚██╗ ██╔╝   |
|   ██████╔╝██║██╔██╗ ██║███████║██████╔╝ ╚████╔╝    |
|   ██╔══██╗██║██║╚██╗██║██╔══██║██╔══██╗  ╚██╔╝     |
|   ██████╔╝██║██║ ╚████║██║  ██║██║  ██║   ██║      |
|   ╚══════╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝      |
|                                                    |
|       {RED}[ ⚔️  ULTIMATE FILE & TEXT CONVERTER ⚔️ ]{CYAN}      |
|____________________________________________________|{RESET}"""
    print(banner)
    
    # 👤 ব্যানারের নিচে আপনার ইনফো প্রিন্ট করা হচ্ছে
    print(f"{YELLOW}{BOLD} 👤 Developer   :{RESET} {GREEN}{DEVELOPER_NAME}{RESET}")
    print(f"{YELLOW}{BOLD} 📦 Repository  :{RESET} {CYAN}{REPO_NAME}{RESET}")
    print(f"{YELLOW}{BOLD} 🚀 Version     :{RESET} {MAGENTA}{VERSION}{RESET}")
    print(f"{YELLOW}{BOLD} 🔗 GitHub Link :{RESET} {BLUE}{GITHUB_URL}{RESET}")
    print(f"{CYAN}-" * 52 + f"{RESET}")

# ১. টেক্সট/স্পেস/ডট/ইমোজি -> বাইনারি
def text_to_binary(text):
    try:
        return ' '.join(f"{byte:08b}" for byte in text.encode('utf-8'))
    except Exception as e:
        return f"{RED}ত্রুটি: রূপান্তর করা সম্ভব হয়নি। ({str(e)}){RESET}"

# ২. বাইনারি -> টেক্সট/ইমোজি
def binary_to_text(binary_str):
    try:
        cleaned_binary = ''.join(c for c in binary_str if c in '01 ')
        binary_values = cleaned_binary.split()
        if not binary_values: return f"{RED}ত্রুটি: কোনো বাইনারি পাওয়া যায়নি!{RESET}"
        
        byte_data = bytearray(int(b, 2) for b in binary_values)
        return byte_data.decode('utf-8')
    except Exception as e:
        return f"{RED}ত্রুটি: ডেটা ডিকোড করা যায়নি। ({str(e)}){RESET}"

# ৩. ছবি বা যেকোনো ফাইল -> বাইনারি ফাইল (.txt)
def file_to_binary_file(file_path, output_txt):
    try:
        if not os.path.exists(file_path):
            return False, "ফাইলটি খুঁজে পাওয়া যায়নি! সঠিক পাথ দিন।"
        
        with open(file_path, 'rb') as f:
            blob = f.read()
            
        binary_str = ' '.join(f"{byte:08b}" for byte in blob)
        
        with open(output_txt, 'w') as f_out:
            f_out.write(binary_str)
            
        return True, f"সফল হয়েছে! সাইজ: {len(blob)} বাইট।"
    except Exception as e:
        return False, str(e)

# ৪. বাইনারি ফাইল (.txt) -> আসল ফাইল
def binary_file_to_file(txt_path, output_file):
    try:
        if not os.path.exists(txt_path):
            return False, "বাইনারি টেক্সট ফাইলটি খুঁজে পাওয়া যায়নি!"
            
        with open(txt_path, 'r') as f:
            binary_str = f.read()
            
        cleaned_binary = ''.join(c for c in binary_str if c in '01 ')
        binary_values = cleaned_binary.split()
        
        byte_data = bytearray(int(b, 2) for b in binary_values)
        
        with open(output_file, 'wb') as f_out:
            f_out.write(byte_data)
            
        return True, "বাইনারি থেকে আসল ফাইল সফলভাবে তৈরি হয়েছে!"
    except Exception as e:
        return False, str(e)

def main():
    while True:
        clear_screen()
        print_banner()
        
        print(f" {GREEN}[১]{RESET} টেক্সট/ইমোজি/স্পেস ➔ বাইনারি টেক্সট")
        print(f" {GREEN}[২]{RESET} বাইনারি টেক্সট ➔ আসল টেক্সট/ইমোজি")
        print(f" {CYAN}[৩] ছবি বা যেকোনো ফাইল ➔ বাইনারি (.txt ফাইল আকারে সেভ হবে){RESET}")
        print(f" {CYAN}[৪] বাইনারি (.txt) ফাইল ➔ পুনরায় আসল ছবি বা ফাইলে রূপান্তর{RESET}")
        print(f" {RED}[৫] এক্সিট (Exit){RESET}")
        print(f"{MAGENTA}-" * 52 + f"{RESET}")
        
        choice = input(f"{BOLD}{YELLOW}আপনার অপশনটি বেছে নিন (১-৫): {RESET}").strip()
        
        if choice in ['1', '১']:
            print(f"\n{GREEN}আপনার ইনপুট দিন (ডট, স্পেস, ইমোজি যা ইচ্ছা):{RESET}")
            user_input = input("> ")
            if user_input == "":
                print(f"{RED}ইনপুট সম্পূর্ণ খালি!{RESET}")
            else:
                print(f"\n{BOLD}{CYAN}➔ বাইনারি ফলাফল:{RESET}\n{YELLOW}{text_to_binary(user_input)}{RESET}")
            input(f"\n{GREEN}মেনুতে ফিরতে এন্টার চাপুন...{RESET}")
            
        elif choice in ['2', '২']:
            user_input = input(f"\n{GREEN}বাইনারি কোডটি পেস্ট করুন:\n> {RESET}")
            print(f"\n{BOLD}{CYAN}➔ আসল আউটপুট:{RESET}\n{YELLOW}{binary_to_text(user_input)}{RESET}")
            input(f"\n{GREEN}মেনুতে ফিরতে এন্টার চাপুন...{RESET}")
            
        elif choice in ['3', '৩']:
            print(f"\n{CYAN}--- ফাইল/ছবি থেকে বাইনারি মোড ---{RESET}")
            file_path = input("যে ছবিটি কনভার্ট করবেন তার পাথ/নাম লিখুন (যেমন: photo.jpg): ").strip()
            out_txt = input("বাইনারি কোডটি যে টেক্সট ফাইলে সেভ হবে তার নাম দিন (যেমন: binary.txt): ").strip()
            
            success, msg = file_to_binary_file(file_path, out_txt)
            if success:
                print(f"\n{BOLD}{GREEN}✓ {msg} আপনার বাইনারি কোডটি '{out_txt}' ফাইলে জমা হয়েছে।{RESET}")
            else:
                print(f"\n{BOLD}{RED}✗ ত্রুটি: {msg}{RESET}")
            input(f"\n{GREEN}মেনুতে ফিরতে এন্টার চাপুন...{RESET}")
            
        elif choice in ['4', '৪']:
            print(f"\n{CYAN}--- বাইনারি থেকে ফাইল/ছবি রিকভারি মোড ---{RESET}")
            txt_path = input("বাইনারি টেক্সট ফাইলের নাম দিন (যেমন: binary.txt): ").strip()
            out_file = input("আসল ফাইলটি কী নামে ফিরিয়ে আনতে চান? (যেমন: recovered_photo.jpg): ").strip()
            
            success, msg = binary_file_to_file(txt_path, out_file)
            if success:
                print(f"\n{BOLD}{GREEN}✓ {msg} আপনার ফাইলটি '{out_file}' নামে তৈরি হয়েছে!{RESET}")
            else:
                print(f"\n{BOLD}{RED}✗ ত্রুটি: {msg}{RESET}")
            input(f"\n{GREEN}মেনুতে ফিরতে এন্টার চাপুন...{RESET}")
            
        elif choice in ['5', '৫']:
            print(f"\n{BOLD}{MAGENTA}ধন্যবাদ! প্রজেক্টটি ব্যবহার করার জন্য। বিদায়! 👋{RESET}")
            break
        else:
            input(f"\n{RED}ভুল অপশন! আবার চেষ্টা করুন...{RESET}")

if __name__ == "__main__":
    main()
