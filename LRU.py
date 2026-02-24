import os
import sys
import string

YELLOW = '\033[93m'
RED = '\033[91m'
RESET = '\033[0m'

def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        print("\033[H\033[J", end="")

def main():
    clear_screen()
    print("ML-M4: ACT4 Activity Name: Least Recently Used")
    print("NAME: Ryan Paul J. Palacios\n")

    try:
        num_frames = int(input("Enter No. of Frames: "))
        num_pages = int(input("Enter No. of Pages: "))
        num_requested = int(input("Enter No. of Requested Pages: "))
    except ValueError:
        print("ERROR: Please enter numbers only.")
        sys.exit()

    page_list = list(string.ascii_uppercase)[:num_pages]
    print(f"\nPAGE LIST: {', '.join(page_list)}")

    print("\nEnter The Requested Pages one at a time (<ENTER> delimited):")
    requested_pages = []
    for i in range(num_requested):
        while True:
            req = input(f"   [{i+1}] Requested Page: ").strip().upper()
            if req in page_list:
                requested_pages.append(req)
                break
            else:
                print(f"   Invalid page! Available pages are: {', '.join(page_list)}")

    frames = [None] * num_frames
    last_used = {}
    history = []
    faults_history = []
    replaced_history = []
    evicted_history = [] 
    
    page_faults = 0
    page_hits = 0

    clear_screen()
    print("============================================================")
    print("ALLOCATION AND DEALLOCATION PROCESS")
    print("============================================================\n")

    for time_step, page in enumerate(requested_pages):
        pf_char = ""
        evicted_page = ""
        alloc_idx = -1
        
        if page in frames:
            page_hits += 1
            faults_history.append(' ')
            alloc_idx = frames.index(page)
            replaced_history.append(alloc_idx)
            evicted_history.append("")
            
        else:
            page_faults += 1
            pf_char = "*"
            faults_history.append('*')
            
            if None in frames:
                alloc_idx = frames.index(None)
            else:
                lru_page = min(frames, key=lambda p: last_used[p])
                alloc_idx = frames.index(lru_page)
                evicted_page = lru_page
                
            frames[alloc_idx] = page
            replaced_history.append(alloc_idx)
            evicted_history.append(evicted_page)
            
        last_used[page] = time_step
        history.append(list(frames))

        print(f"Step {time_step + 1}:")
        print(f"                   {page} - allocation | Deallocation ")
        
        for i in range(num_frames):
            f_val = frames[i] if frames[i] is not None else ""
            
            if i == alloc_idx and pf_char == "*":
                f_disp = f"{YELLOW}{f_val:<22}{RESET}"
            else:
                f_disp = f"{f_val:<22}"
                
            dealloc_val = f"{RED}{evicted_page}{RESET}" if (i == alloc_idx and evicted_page != "") else ""
            
            print(f"Frame {i+1}     {f_disp} |   {dealloc_val}")
            
        print(f"PF: {pf_char}")

        if time_step < len(requested_pages) - 1:
            input("\nThen press Enter to next allocation...\n")
        else:
            input("\nProcess Complete! Press Enter to view the FINAL RESULT...")

    clear_screen()
    
    header_len = 15 + (len(requested_pages) * 6)
    print("=" * header_len)
    print("PAGE ALLOCATION FINAL SUMMARY (LRU)".center(header_len))
    print("=" * header_len)
    
    header = f"{'Req Pages':<10} |"
    for p in requested_pages:
        header += f" {p:^3} |"
    print(header)
    print("-" * len(header))

    for f_idx in range(num_frames):
        row = f"Frame {f_idx + 1:<4} |"
        for step_idx in range(len(requested_pages)):
            val = history[step_idx][f_idx]
            disp = val if val is not None else " "
            
            if f_idx == replaced_history[step_idx] and evicted_history[step_idx] != "":
                colored_disp = f"{RED}{disp:^3}{RESET}"
                row += f" {colored_disp} |"
            else:
                row += f" {disp:^3} |"
                
        print(row)

    print("-" * len(header))

    pf_row = f"{'PF':<10} |"
    for pf in faults_history:
        pf_row += f" {pf:^3} |"
    print(pf_row)
    print("=" * len(header))

    print(f"\nNo. of Page Faults = {page_faults}")
    print(f"No. of Page Hits   = {page_hits}\n")

if __name__ == "__main__":
    main()