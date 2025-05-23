import json
from bs4 import BeautifulSoup
import re
from urllib.parse import urlparse, parse_qs

def get_video_id_from_url(url):
    """Extracts the YouTube video ID from a URL."""
    if not url:
        return None
    try:
        parsed_url = urlparse(url)
        if "youtube.com" in parsed_url.hostname:
            if parsed_url.path == "/watch":
                return parse_qs(parsed_url.query).get("v", [None])[0]
            if parsed_url.path.startswith("/embed/"):
                return parsed_url.path.split("/embed/")[1].split("?")[0]
            if parsed_url.path.startswith("/shorts/"):
                return parsed_url.path.split("/shorts/")[1].split("?")[0]
        elif "youtu.be" in parsed_url.hostname:
            return parsed_url.path[1:].split("?")[0]
    except Exception as e:
        print(f"Error parsing URL {url}: {e}")
    return None

def extract_youtube_history(html_filepath):
    """
    Parses the YouTube watch history HTML file and extracts relevant data.
    """
    extracted_items = []
    parse_errors = 0

    try:
        with open(html_filepath, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except FileNotFoundError:
        print(f"Error: File not found at {html_filepath}")
        return None
    except Exception as e:
        print(f"Error reading file {html_filepath}: {e}")
        return None

    soup = BeautifulSoup(html_content, 'html.parser')

    # --- !!! CRITICAL AREA FOR ADJUSTMENT !!! ---
    # You MUST inspect your watch-history.html and adjust this selector.
    # This selector should target the main container for EACH video entry.
    # Common examples:
    # - 'div.content-cell' (often seen in older Takeout HTML)
    # - soup.find_all('div', class_=re.compile(r'mdl-grid')) then iterate and find sub-divs
    # - Look for repeating divs that contain a video link, channel, and date.
    #
    # For newer "My Activity" HTML exports, the structure might be more complex,
    # often involving nested divs. You might need to find a parent div and then
    # iterate through its children or use more specific descendant selectors.
    #
    # Example if entries are like <div class="outer-cell ..."><div class="content-cell ...">
    # video_entries = soup.find_all('div', class_=lambda x: x and 'content-cell' in x and 'mdl-cell--6-col' in x)
    #
    # Or a simpler but potentially broader one (TEST THOROUGHLY):
    video_entries_selector = 'div.content-cell'  # <-- ADJUST THIS!
    # video_entries_selector = 'div.outer-cell' # Another common one if content-cell is nested
    # Consider a more robust selector if the above are too generic.
    # For example, if each entry has a unique data attribute or a combination of classes.
    # --- END CRITICAL AREA ---

    video_entries = soup.select(video_entries_selector)
    print(f"Found {len(video_entries)} potential video entries using selector: '{video_entries_selector}'")

    if not video_entries:
        print(f"Warning: No video entries found using the selector '{video_entries_selector}'.")
        print("Please inspect your HTML file and adjust the selector in the Python script.")
        print("Look for repeating <div> elements that contain individual video watch records.")
        return None


    for index, entry in enumerate(video_entries):
        item = {}
        success = True

        # --- Video Title and URL ---
        # This usually finds an <a> tag with a youtube.com/watch?v=... link
        video_link_element = entry.find('a', href=re.compile(r"youtube\.com/watch\?v="))
        if video_link_element and video_linkElement.get('href'):
            item['videoTitle'] = video_link_element.get_text(strip=True).replace("Watched ", "")
            item['videoUrl'] = video_link_element['href']
            item['videoId'] = get_video_id_from_url(item['videoUrl'])
            if not item['videoId']:
                print(f"Entry {index}: Could not extract videoId from URL: {item['videoUrl']}")
                success = False
        else:
            # Fallback: sometimes the title is there but the href is missing or different
            # This part might need more specific selectors if the primary one fails
            all_links = entry.find_all('a')
            if all_links:
                # Try to find a link that looks like a video title but might not have a standard watch URL
                # This is very heuristic
                potential_title_link = None
                for link_tag in all_links:
                    if link_tag.get_text(strip=True) and not (link_tag.get('href') and ('channel' in link_tag['href'] or '/@' in link_tag['href'])):
                        potential_title_link = link_tag
                        break # Take the first plausible one
                if potential_title_link:
                    item['videoTitle'] = potential_title_link.get_text(strip=True).replace("Watched ", "")
                    item['videoUrl'] = potential_title_link.get('href', 'N/A')
                    item['videoId'] = get_video_id_from_url(item['videoUrl']) if item['videoUrl'] != 'N/A' else f"unknown-title-based-video-{index}"
                else:
                    item['videoTitle'] = "Unknown Title"
                    item['videoUrl'] = "N/A"
                    item['videoId'] = f"unknown-video-{index}"
                    success = False
                    print(f"Entry {index}: Could not find standard video link/title element.")
            else:
                item['videoTitle'] = "Unknown Title"
                item['videoUrl'] = "N/A"
                item['videoId'] = f"unknown-video-{index}"
                success = False
                print(f"Entry {index}: Could not find any link/title element.")


        # --- Channel Name ---
        channel_name = "Unknown Channel"
        # Try to find a link to a channel first
        channel_link_element = entry.find('a', href=re.compile(r"youtube\.com/(channel/|@)"))
        if channel_link_element:
            channel_name = channel_link_element.get_text(strip=True)
        else:
            # Fallback: If no direct channel link, look for other <a> tags that aren't the video link.
            # This is heuristic and might need adjustment based on HTML structure.
            all_links = entry.find_all('a')
            for link_tag in all_links:
                href = link_tag.get('href')
                link_text = link_tag.get_text(strip=True)
                # Avoid using the video title link itself as the channel
                if href and link_text and link_text != item.get('videoTitle', ''):
                    if "youtube.com/" in href and not "watch?v=" in href: # Could be a channel, user, or other YouTube link
                        channel_name = link_text
                        break # Take the first plausible one
            # If still not found, sometimes it's just text after the video link or title.
            # This is very dependent on the HTML structure.
            # Example: If channel name is often the text of the second <a> tag after filtering
            if channel_name == "Unknown Channel" and len(all_links) > 1:
                # Iterate through links, skip the one we identified as video_link_element
                for link_tag in all_links:
                    if link_tag != video_link_element and link_tag.get_text(strip=True):
                        # A very basic assumption that a non-video link might be the channel
                        channel_name = link_tag.get_text(strip=True)
                        break


        item['channelName'] = channel_name

        # --- Watched Timestamp ---
        # Timestamps are often plain text within the entry.
        # Regex to find common date-time patterns from Google Takeout.
        # Example: "Jan 1, 2023, 10:00:00 AM PST" or "1 Jan 2023, 10:00:00 GMT" or "2023-01-01 10:00:00 UTC"
        timestamp_text = "N/A"
        entry_text_content = entry.get_text(separator=" ", strip=True) # Get all text from the entry

        # More robust regex for various timestamp formats seen in Takeout
        # Try specific formats first
        time_patterns = [
            r"\b\w{3}\s\d{1,2},\s\d{4},\s\d{1,2}:\d{2}:\d{2}\s[AP]M\s[A-Z]{3,4}\b", # Jan 1, 2023, 10:00:00 AM PST
            r"\b\d{1,2}\s\w{3}\s\d{4},\s\d{1,2}:\d{2}:\d{2}\s[A-Z]{3,4}\b",       # 1 Jan 2023, 10:00:00 GMT
            r"\b\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z\b",                 # 2023-01-01T10:00:00Z (ISO 8601 UTC)
            r"\b\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}\sUTC\b"                    # 2023-01-01 10:00:00 UTC
        ]
        found_time = False
        for pattern in time_patterns:
            time_match = re.search(pattern, entry_text_content)
            if time_match:
                timestamp_text = time_match.group(0)
                found_time = True
                break
        
        if not found_time:
             # A more generic attempt if specific patterns fail
            generic_time_match = re.search(r"(\b\w+\s\d{1,2},\s\d{4}\b.*?AM|\b\w+\s\d{1,2},\s\d{4}\b.*?PM|\b\d{1,2}\s\w+\s\d{4}\b|\b\d{4}-\d{2}-\d{2}\b)", entry_text_content)
            if generic_time_match:
                timestamp_text = generic_time_match.group(0).strip()


        item['watchedAt'] = timestamp_text

        if not success:
            parse_errors += 1
            print(f"--- Potential issue with entry {index} ---")
            print(f"  Raw entry HTML snippet: {str(entry)[:200]}...") # Print a snippet for debugging
            print(f"  Extracted: {item}")
            print(f"------------------------------------")


        extracted_items.append(item)

    print(f"\nExtraction Summary:")
    print(f"Successfully processed {len(extracted_items)} items.")
    if parse_errors > 0:
        print(f"Encountered issues with {parse_errors} items (some data might be missing/incorrect - check console output for details).")
    else:
        print("No obvious parsing errors encountered for the main fields.")

    return extracted_items


if __name__ == "__main__":
    # Get filepath from user input
    # html_file = input("Enter the path to your watch-history.html file: ").strip()
    # For testing, you can hardcode the path:
    html_file = "watch-history.html" # IMPORTANT: Make sure this file is in the same directory as the script, or provide the full path.

    if not html_file:
        print("No filepath provided. Exiting.")
    else:
        print(f"Attempting to process: {html_file}")
        youtube_data = extract_youtube_history(html_file)

        if youtube_data:
            output_filename = "my_youtube_data.json"
            try:
                with open(output_filename, 'w', encoding='utf-8') as outfile:
                    json.dump(youtube_data, outfile, indent=2, ensure_ascii=False)
                print(f"\nSuccessfully extracted data to {output_filename}")
                print(f"You can now use this JSON file with your D3.js visualization.")
            except Exception as e:
                print(f"Error writing JSON to file: {e}")
        else:
            print("\nNo data was extracted. JSON file not created.")
            print("Please review the script, especially the CSS selectors, and your HTML file structure.")