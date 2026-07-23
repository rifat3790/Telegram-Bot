from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)
import csv
import urllib.request
import io
import re
import os
import json
import hashlib
from datetime import datetime, time, timezone, timedelta

TOKEN = "8792351236:AAE4VTllcYaaSMVNo4qMfCg_pj49919INsY"

USER_MENTIONS = {
    "refayet": "@Rifat_CC",
    "ibrahim": "@ibrahim_57",
    "ashfak": "@ashfak_CC",
    "nitto": "@nitto084",
    "sajjad": "@Sajjad_hossain19",
    "nirob": "@nirob_cc",
    "muzahid": "@Muzahid_111",
    "ismail": "@Ismail_CC",
    "muhaimenul": "@ratul7272",
    "ratul": "@ratul7272",
    "ratan": "@ratanchowdhury360"
}


PAYMENT_MSGS = [
    """To set up the pa-yment method, please follow the steps below:

If you would like me to set up the Shopify pa-yment method for you, I would need the following information:

01. Full Name
02. Full Address
03. Date of Birth
04. Social Security Number(SSN)
05. TAX ID
06. Ban-k Account N-umber
07. Residential address document (such as a utility bill, bank statement, or official letter showing your name and address)
08. Identity document (such as a passport, national ID card, or driver’s license)
09. Ph_one Number
10. Shopify store main login.

Or, if you can set up pa-yment gateway from your end. You can see the pa-yment gateway setup instructions, please follow these steps-

>> Go to the Shopify Admin panel
>> Click Settings
>> Click Pa-yment Options

From here, you will see all available pa-yment methods, including Shopify Pa-yments, Pa-yPal, and Manual Pa-yment Methods.

For further assistance, I’ve also provided a helpful video on how to set up the pa-yment method:

Here is this URL: https://docs.google.com/document/d/1shb2g9yXsYfxwzl2-i8McwZfDZ9TcazvkKLsblHHxZk/edit?usp=sharing

Please follow the instructions and set up the pa-yment method on your end. If you encounter any issues or need further assistance, feel free to let me know. I’m here to help and will take care of the rest.

Thank you.""",

    """Here are the p_ayment instructions: 

If you can provide me with the following information, I can set the Shopify pa-yment method for you:

01. Full Name
02. Full Address
03. Date of Birth
04. Social Security Number(SSN)
05. TAX ID
06. Ban-k Account N-umber

If you feel any hesitation in providing the above information, you can set up pa-yment gateway from your end following these steps-

>> Go to the Admin panel
>> Click Settings
>> Click Pa-yment Options

Then you can see all the pa-yment options like Shopify Pa-yment, Pa-ypal, and Manual pa-yment methods.

Also, you can see the video on how you can add the pa-yment method to your store.

Here is this URL:  https://docs.google.com/document/d/1shb2g9yXsYfxwzl2-i8McwZfDZ9TcazvkKLsblHHxZk/edit?usp=sharing

Please follow the instructions and set up the pa_yment method from your end. If you face any issues with that, please let me know.

Thank you.""",

    """P-ayment instructions

Note:  I checked and noticed that you didn't set up your pa-yment getaway to your store. So I've sent you instructions on how can you set up the pa-yment getaway to your store. Please follow the instructions.

For pa-yment method instruction:

To check the pa-yment method, you need to follow some steps: 

 >> Go to the Admin panel
>> Click Settings
>> Click Pa-yment Options

Then you can see all the pa-yment options, like Shopify Pa-yment, Pa-ypal, and Manual pa-yment methods.

Also, you can see the video on how you can add the pa-yment method to your store. Here is the URL: https://docs.google.com/document/d/1MXPahESNwNxFQh-UcLupywqVmZiRqIMVx1DVWgBN_qw/edit?usp=sharing

Please follow the instructions and set up the pa_yment method from your end. If you face any issues with that, please let me know.

Thank you.""",

    """Hi Gilansah,

I trust this message finds you in good health and spirits.

I completely understand your concern, and you are right that you have already paid for the pa-yment method integration. I want to clarify the process from my side, so everything is smooth:

As you know, to connect the pa_yment method on your Shopify store, I need your Shopify main login credentials and your Pa_yPal login credentials. Once I have these, I can immediately set up the pa_yment method for you.

Secondly, if you prefer not to share the login credentials, we can arrange a quick meeting where I can guide you and complete the pa_yment setup directly.

I hope this explains my thinking and the current situation clearly. Please let me know which option works best for you so we can proceed without delay.

Thank you for your understanding and cooperation."""
]


FOLLOWUP_MSGS = [
    """Hi there,

I hope you are doing well.

Do you need any modifications, adjustments, or support from my side? If you need any help, please feel free to let me know.

Or, if everything looks good on your end, please confirm so I can proceed with the project delivery.

Please don’t worry, after delivery, I will provide 30 days of ongoing support. During this time, if you need any modifications or adjustments, feel free to contact me via my Fiverr inbox, and I will take care of everything.

Thank you.""",

    """Hi there,

I hope you're doing well.

I just wanted to check if you had a chance to review the last update I sent. Please review everything and let me know if you'd like any changes or modifications. I’ll be happy to make any adjustments as needed.

You can view the draft here: https://fitestore-2.myshopify.com

Also, If everything looks good, may I deliver the project to you?

No worries about the delivery; you will receive 30 days of ongoing support from me. If you need any modifications, feel free to let me know.

Thank you for your support and cooperation.

Best regards.""",

    """As per your instructions, I—------

1. Note: Also, I've completed all of the tasks on my end. If everything looks good, can I deliver this project to you?

No worries about the project delivery. After delivery, if you need any changes or modifications, you can let me know in my "Fiverr Inbox". I will take care of the rest.

Please let me know your thoughts.

Thank you.""",

    """2. 

Since I have completed all of the tasks and modifications from my end. So, can I deliver the project to you?

No worries about this project. After delivery, I will give 30 days of ongoing support to you. In the support period, if you need any changes or modifications, you can let me know in my "Fiverr inbox". I'll take care of the rest.

Please find the result at your end and let me know your thoughts.

Thank you.""",

    """Hi There,

Hope you are doing well. 

Take your time to review, and whenever you're available, feel free to let me know if you’d like any changes or adjustments. I’m here to refine everything based on your feedback.

If everything looks good, can I deliver this project to you?

No worries about this project. After delivery, I will give you 30 days of ongoing support. In the support period, if you need any changes or modifications, you can let me know in my "Fiverr inbox.". I'll take care of the rest.

Please let me know if you need any changes or modifications.

Thank you."""
]


DELIVERY_MSGS = [
    """Since I have completed all of the tasks, so I am delivering this project to you.

No worries about the delivery. if you need any changes or modifications, please let me know in my "Fiverr inbox" and then I'll work on it and get back to you with an update asap.

Also, you will get 30 days of ongoing support from me. So the delivery will not be a problem.

Feel free to share if you need any changes or modifications I'm happy to modify them. Hope you understand my concern.

Thank you so much.""",

    """--------------------------------------------------------------------------------------------------------------------------------------------------


Since I have completed all tasks from my end, I am delivering this project to you.

No worries about this project. Based on my work, you will get 30 days of ongoing support for this project. In this support period, if you need any changes or modifications, you can let me know in my "Fiverr Inbox". I will take care of the rest.

If everything looks great, please accept the job.

It's a pleasure to work with you, and I hope we'll work together in the future.

Thank you!


--------------------------------------------------------------------------------------------------------------------------------------------------""",

    """Milestore Deliver msg 

Since I have completed the first milestone tasks from my end, I am delivering this project to you.

No worries about this project. in the second milestone, If you need any changes or modifications, you can let me know on my "Fiverr Inbox" or "Order page.". I will take care of the rest.

If everything looks great, please accept the first milestone. I will start working on the second milestone.

Thank you!"""
]


EXTEND_MSGS = [
    """Hi there,

Since the project delivery date is nearing and need your times, I am sending you a delivery date extension.

Please accept the delivery date extension from your end so that we can have a safe project.

Thank you.""",

    """Hi there,

Since you need time to review my work update, I am sending you an extension on the delivery date.

Please accept the delivery date extension from your end so that we can have a safe project.

Thank you.""",

    """Hi there,

I hope you are doing well.

Since you need time to review my work update . The delivery timeline is about to end. So, I'm sending you an extension request.

Please accept the extension request to proceed with the work smoothly.

Thank you."""
]

def parse_timeline_to_hours(timeline_str):
    timeline_str = timeline_str.strip().lower()
    if not timeline_str:
        return 9999
    
    match_days = re.match(r'^(\d+)\s*days?', timeline_str)
    if match_days:
        return int(match_days.group(1)) * 24
    
    days = 0
    hours = 0
    
    d_match = re.search(r'(\d+)\s*d', timeline_str)
    if d_match:
        days = int(d_match.group(1))
        
    h_match = re.search(r'(\d+)\s*h', timeline_str)
    if h_match:
        hours = int(h_match.group(1))
        
    if d_match or h_match or re.search(r'(\d+)\s*m', timeline_str):
        return (days * 24) + hours
        
    return 9999

def get_warning_projects():
    url = 'https://docs.google.com/spreadsheets/d/1IRIDbowvg0qM9wqNMxegwqz4jNGl6bj9UThL0NjYScQ/export?format=csv'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        content = response.read().decode('utf-8')
        reader = csv.DictReader(io.StringIO(content))
        results = []
        for row in reader:
            timeline_str = row.get('Timeline', '')
            hours = parse_timeline_to_hours(timeline_str)
            if hours <= 48:
                results.append(row)
        return results
    except Exception as e:
        print(f"Error fetching sheet: {e}")
        return []

CHAT_IDS_FILE = 'group_chat_ids.json'

def load_group_chat_ids():
    chat_ids = set()
    if os.path.exists('group_chat_id.txt'):
        try:
            with open('group_chat_id.txt', 'r') as f:
                val = f.read().strip()
                if val:
                    chat_ids.add(int(val))
        except Exception:
            pass
    if os.path.exists(CHAT_IDS_FILE):
        try:
            with open(CHAT_IDS_FILE, 'r') as f:
                for cid in json.load(f):
                    chat_ids.add(int(cid))
        except Exception:
            pass
    return chat_ids

def save_group_chat_id(chat_id):
    chat_ids = load_group_chat_ids()
    chat_ids.add(int(chat_id))
    with open(CHAT_IDS_FILE, 'w') as f:
        json.dump(list(chat_ids), f)

def check_and_save_group_chat(update):
    if update and update.effective_chat and update.effective_chat.type in ['group', 'supergroup']:
        save_group_chat_id(update.effective_chat.id)

async def set_group(update, context):
    if update.effective_chat and update.effective_chat.type in ['group', 'supergroup']:
        save_group_chat_id(update.effective_chat.id)
        await update.message.reply_text("This group has been registered to receive daily warnings and automatic issue alerts!")
    else:
        await update.message.reply_text("Please run this command inside a group.")

async def test_warning(update, context):
    chat_id = update.message.chat_id
    await update.message.reply_text("Checking for projects with <= 48h timeline...")
    projects = get_warning_projects()
    if not projects:
        await update.message.reply_text("No projects found with <= 48 hours timeline!")
        return
    await send_warnings_to_chat(context, chat_id, projects)

async def daily_warning_job(context: ContextTypes.DEFAULT_TYPE):
    chat_ids = load_group_chat_ids()
    if chat_ids:
        projects = get_warning_projects()
        if projects:
            for cid in chat_ids:
                await send_warnings_to_chat(context, cid, projects)

async def send_warnings_to_chat(context, chat_id, projects):
    msg_chunks = []
    current_chunk = "⚠️ <b>WARNING: Projects with <= 48 Hours Timeline</b> ⚠️\n\n"
    for r in projects:
        part = f"👤 Client: {r.get('Client Name', '') or 'N/A'}\n"
        part += f"👥 Team: {r.get('Assign Team', '') or 'N/A'}\n"
        part += f"📊 Status: {r.get('Status', '') or 'N/A'}\n"
        part += f"⏳ Timeline: {r.get('Timeline', '') or 'N/A'}\n"
        part += "---------------------------------------\n"
        
        if len(current_chunk) + len(part) > 4000:
            msg_chunks.append(current_chunk)
            current_chunk = part
        else:
            current_chunk += part
            
    if current_chunk:
        msg_chunks.append(current_chunk)
        
    for chunk in msg_chunks:
        try:
            await context.bot.send_message(chat_id=chat_id, text=chunk, parse_mode='HTML')
        except Exception as e:
            print(f"Failed to send warning: {e}")


def search_projects(name):
    url = 'https://docs.google.com/spreadsheets/d/1IRIDbowvg0qM9wqNMxegwqz4jNGl6bj9UThL0NjYScQ/export?format=csv'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        content = response.read().decode('utf-8')
        reader = csv.DictReader(io.StringIO(content))
        results = []
        name_lower = name.lower()
        for row in reader:
            assign_team = row.get('Assign Team', '')
            if name_lower in assign_team.lower():
                results.append(row)
        return results
    except Exception as e:
        print(f"Error fetching sheet: {e}")
        return None

def format_project_results(name, results):
    if not results:
        return None
    
    msg_chunks = []
    current_chunk = f"Projects for {name}:\n\n"
    for r in results:
        client_name = r.get('Client Name', '') or 'N/A'
        assign_team = r.get('Assign Team', '')
        names = [n.strip() for n in assign_team.split('/') if n.strip()]
        other_names = [n for n in names if n.lower() != name.lower() and n.lower() not in ['cc', 'cm']]
        if other_names:
            client_name += f" (Shared with {', '.join(other_names)})"
            
        part = f"👤 Client: {client_name}\n"
        part += f"📁 Profile: {r.get('Profile Name', '') or 'N/A'}\n"
        part += f"🏷️ Order ID: {r.get('Order ID', '') or 'N/A'}\n"
        part += f"📊 Status: {r.get('Status', '') or 'N/A'}\n"
        part += f"💰 Value: {r.get('Value', '') or 'N/A'}\n"
        part += f"⏳ Timeline: {r.get('Timeline', '') or 'N/A'}\n"
        part += f"🔗 Link: {r.get('Spreadsheet Link', '') or 'N/A'}\n"
        part += "---------------------------------------\n"
        
        if len(current_chunk) + len(part) > 4000:
            msg_chunks.append(current_chunk)
            current_chunk = part
        else:
            current_chunk += part
            
    if current_chunk:
        msg_chunks.append(current_chunk)
        
    return msg_chunks


def get_assign_name_from_row(row):
    for key in ['Assign Name', 'Assign Team', '']:
        if key in row and row[key]:
            val_str = str(row[key])
            if any(suffix in val_str.lower() for suffix in ['/cc', '/cm', '/cw']):
                return val_str
    for key, value in row.items():
        if key is not None and value:
            val_str = str(value)
            if any(suffix in val_str.lower() for suffix in ['/cc', '/cm', '/cw']):
                return val_str
    if None in row and row[None]:
        for val in row[None]:
            if val:
                val_str = str(val)
                if any(suffix in val_str.lower() for suffix in ['/cc', '/cm', '/cw']):
                    return val_str
    return ''

def get_cc_issues():
    url = 'https://docs.google.com/spreadsheets/d/1ic9UMVX0FFsAyz0TZ-_lGKj_D9NornoGhq38KTRtM54/export?format=csv&gid=1412843338'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        content = response.read().decode('utf-8')
        reader = csv.DictReader(io.StringIO(content))
        results = []
        for row in reader:
            assign_name = get_assign_name_from_row(row)
            row['Assign Name'] = assign_name
            if '/cc' in assign_name.lower():
                results.append(row)
        return results
    except Exception as e:
        print(f"Error fetching issues sheet: {e}")
        return None

def format_issue_results(results):
    if not results:
        return ["No issues found with /CC in Assign Name."]
    
    from collections import defaultdict
    
    grouped = defaultdict(list)
    for r in results:
        assign_raw = r.get('Assign Name', '')
        emp_names_str = assign_raw.replace('/CC', '').replace('/cc', '').strip()
        names = [n.strip() for n in emp_names_str.split('/') if n.strip()]
        for emp_name in names:
            grouped[emp_name].append(r)
            
    employees = sorted(list(grouped.keys()))
    if not employees:
        return ["No issues found."]
        
    msg_chunks = []
    current_chunk = "📋 <b>Pending /CC Issues</b> 📋\n\n"
    
    THEMES = ["🔴", "🔵", "🟢", "🟠", "🟣", "🟤", "⚫", "⚪"]
    
    for i, emp_name in enumerate(employees):
        theme_emoji = THEMES[i % len(THEMES)]
        issues = grouped[emp_name]
        
        part = f"{theme_emoji} <b>Employee: {emp_name}</b> <i>(Total: {len(issues)})</i>\n"
        part += "<blockquote>"
        
        for idx, iss in enumerate(issues):
            client_key = "Client's Name"
            client_name = iss.get(client_key, '') or 'N/A'
            
            assign_raw = iss.get('Assign Name', '')
            orig_names = [n.strip() for n in assign_raw.replace('/CC', '').replace('/cc', '').strip().split('/') if n.strip()]
            other_names = [n for n in orig_names if n.lower() != emp_name.lower() and n.lower() not in ['cc', 'cm']]
            if other_names:
                client_name += f" (+{','.join(other_names)})"
                
            note = iss.get('Special Notes', '') or 'N/A'
            note_lower = note.lower().strip()
            
            part += f"👤 <b>Client: {client_name}</b>\n"
            
            if note_lower and note_lower != 'need to check' and note_lower != 'n/a':
                part += f"🚨 <b>Note: {note}</b> 🚨\n"
            
            if idx < len(issues) - 1:
                part += "〰️〰️〰️〰️〰️〰️〰️〰️〰️\n"
                
        part += "</blockquote>\n"
        
        if len(current_chunk) + len(part) > 4000:
            msg_chunks.append(current_chunk)
            current_chunk = part
        else:
            current_chunk += part
            
    if current_chunk:
        msg_chunks.append(current_chunk)
        
    return msg_chunks

async def handle_issue(update, context):
    check_and_save_group_chat(update)
    await update.message.reply_text("Fetching /CC issues...")
    results = get_cc_issues()
    if results is None:
        await update.message.reply_text("Failed to fetch issues.")
        return
        
    formatted_chunks = format_issue_results(results)
    for chunk in formatted_chunks:
        await update.message.reply_text(chunk, parse_mode='HTML', disable_web_page_preview=True)



async def start(update, context):
    await update.message.reply_text(
        "Commands:\n\npayment\nfollowup\ndelivery\nextend"
    )

ALERTS_FILE = "alerts.json"
NOTIFIED_FILE = "notified_issues.json"
NOTIFIED_GROUP_FILE = "notified_group_issues.json"
CONGRATS_FILE = "congrats_state.json"

def load_congrats_state():
    if os.path.exists(CONGRATS_FILE):
        try:
            with open(CONGRATS_FILE, 'r') as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def save_congrats_state(data):
    with open(CONGRATS_FILE, 'w') as f:
        json.dump(data, f)

def load_alerts():
    if os.path.exists(ALERTS_FILE):
        try:
            with open(ALERTS_FILE, 'r') as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def save_alerts(data):
    with open(ALERTS_FILE, 'w') as f:
        json.dump(data, f)

def load_notified():
    if os.path.exists(NOTIFIED_FILE):
        try:
            with open(NOTIFIED_FILE, 'r') as f:
                return set(json.load(f))
        except Exception:
            return set()
    return set()

def save_notified(data):
    with open(NOTIFIED_FILE, 'w') as f:
        json.dump(list(data), f)

def load_notified_group():
    if os.path.exists(NOTIFIED_GROUP_FILE):
        try:
            with open(NOTIFIED_GROUP_FILE, 'r') as f:
                return set(json.load(f))
        except Exception:
            return set()
    return set()

def save_notified_group(data):
    with open(NOTIFIED_GROUP_FILE, 'w') as f:
        json.dump(list(data), f)

async def alerton(update, context):
    if not context.args:
        await update.message.reply_text("Please provide your name exactly as it appears in the sheet. Example: /alerton Refayet")
        return
        
    name = context.args[0]
    chat_id = update.effective_chat.id
    
    alerts = load_alerts()
    alerts[name.lower()] = chat_id
    save_alerts(alerts)
    
    await update.message.reply_text(f"✅ Success! You will now receive automatic notifications for issues assigned to '{name}/CC'.")

async def check_new_issues(context: ContextTypes.DEFAULT_TYPE):
    results = get_cc_issues()
    if results is None:
        return
        
    now_bd = datetime.now(timezone(timedelta(hours=6)))
    today_str = now_bd.strftime("%Y-%m-%d")
    congrats_state = load_congrats_state()
    
    if len(results) > 0:
        if congrats_state.get("sent"):
            congrats_state["sent"] = False
            save_congrats_state(congrats_state)
    elif len(results) == 0 and now_bd.hour >= 17:
        if congrats_state.get("date") != today_str or not congrats_state.get("sent"):
            group_chat_ids = load_group_chat_ids()
            if group_chat_ids:
                congrats_msg = (
                    "🎉 <b>CONGRATULATIONS TEAM! ALL ISSUES CLEARED!</b> 🎉\n\n"
                    "✨ <i>Outstanding work everyone! All pending /CC issues have been successfully resolved for today.</i>\n\n"
                    "🏆 <b>Daily Milestone Achieved:</b>\n"
                    "• <b>Status:</b> 100% Cleared (0 Pending Issues)\n"
                    "• <b>Team Effort:</b> Exceptional\n"
                    "• <b>Office Wrap-Up:</b> Ready to sign off!\n\n"
                    "<i>\"Great teamwork turns challenges into achievements. Have a wonderful evening!\"</i>\n\n"
                    "👏 <b>Kudos to Code Commandos Team!</b> 🚀"
                )
                for g_id in group_chat_ids:
                    try:
                        await context.bot.send_message(chat_id=g_id, text=congrats_msg, parse_mode='HTML')
                    except Exception as e:
                        print(f"Failed to send congrats to {g_id}: {e}")
                        
                congrats_state = {"date": today_str, "sent": True}
                save_congrats_state(congrats_state)
                
    if not results:
        return
        
    alerts = load_alerts()
    group_chat_ids = load_group_chat_ids()
    
    if not alerts and not group_chat_ids:
        return
        
    notified_personal = load_notified()
    notified_group = load_notified_group()
    
    new_notified_p = False
    new_notified_g = False
    
    for r in results:
        client_name = r.get("Client's Name", '') or 'N/A'
        profile_name = r.get("Profile Name", '') or 'N/A'
        note = r.get('Special Notes', '') or 'N/A'
        link = r.get('Conversation Page URL', '') or '#'
        assign_raw = r.get('Assign Name', '')
        
        emp_names_str = re.sub(r'/(cc|cm|cw)', '', assign_raw, flags=re.IGNORECASE).strip()
        names = [n.strip() for n in emp_names_str.split('/') if n.strip()]
        
        for emp_name in names:
            emp_lower = emp_name.lower()
            
            issue_str = f"{client_name}|{profile_name}|{assign_raw}|{emp_lower}".encode('utf-8')
            issue_hash = hashlib.md5(issue_str).hexdigest()
            
            # Personal alert via /alerton
            if emp_lower in alerts and issue_hash not in notified_personal:
                chat_id = alerts[emp_lower]
                other_names = [n for n in names if n.lower() != emp_lower and n.lower() not in ['cc', 'cm']]
                client_display = client_name
                if other_names:
                    client_display += f" (+{','.join(other_names)})"
                    
                note_lower = note.lower().strip()
                note_display = f"🚨 <b>Special Note:</b> {note}\n" if note_lower and note_lower not in ['need to check', 'n/a'] else ""
                
                msg = f"⚡ <b>NEW ISSUE ASSIGNED TO YOU ({emp_name})!</b> ⚡\n\n"
                msg += f"👤 <b>Client:</b> {client_display}\n"
                if note_display:
                    msg += f"{note_display}"
                
                try:
                    await context.bot.send_message(chat_id=chat_id, text=msg, parse_mode='HTML', disable_web_page_preview=True)
                    notified_personal.add(issue_hash)
                    new_notified_p = True
                except Exception as e:
                    print(f"Failed to send alert to {emp_name}: {e}")
            
            # Group instant mention alert for mapped members
            if emp_lower in USER_MENTIONS and group_chat_ids and issue_hash not in notified_group:
                mention_tag = USER_MENTIONS[emp_lower]
                other_names = [n for n in names if n.lower() != emp_lower and n.lower() not in ['cc', 'cm']]
                client_display = client_name
                if other_names:
                    client_display += f" (+{','.join(other_names)})"
                    
                note_lower = note.lower().strip()
                note_display = f"🚨 <b>Special Note:</b> {note}\n" if note_lower and note_lower not in ['need to check', 'n/a'] else ""
                
                msg = f"⚡ <b>NEW ISSUE ASSIGNED!</b> ⚡\n\n"
                msg += f"👤 <b>Assignee:</b> {emp_name} ({mention_tag})\n"
                msg += f"🏢 <b>Client:</b> {client_display}\n"
                if note_display:
                    msg += f"{note_display}"
                msg += f"\n<i>Automated Alert | Code Commandos Bot</i>"
                
                sent_any = False
                for g_id in group_chat_ids:
                    try:
                        await context.bot.send_message(chat_id=g_id, text=msg, parse_mode='HTML', disable_web_page_preview=True)
                        sent_any = True
                    except Exception as e:
                        print(f"Failed to send group mention alert for {emp_name} to {g_id}: {e}")
                
                if sent_any:
                    notified_group.add(issue_hash)
                    new_notified_g = True
        
    if new_notified_p:
        save_notified(notified_personal)
    if new_notified_g:
        save_notified_group(notified_group)

async def send_cc_summary(context, title, banner):
    group_chat_ids = load_group_chat_ids()
    if not group_chat_ids:
        return
        
    results = get_cc_issues()
    if results is None:
        return
        
    if not results:
        msg = f"{title}\n\n{banner}\n\n🎉 <i>No pending /CC issues found right now! Great job team!</i>"
        for g_id in group_chat_ids:
            try:
                await context.bot.send_message(chat_id=g_id, text=msg, parse_mode='HTML')
            except Exception as e:
                print(f"Failed to send summary to {g_id}: {e}")
        return

    from collections import defaultdict
import utils.transport
import utils.session
    grouped = defaultdict(list)
    mentions_to_tag = set()
    
    for r in results:
        assign_raw = r.get('Assign Name', '')
        emp_names_str = assign_raw.replace('/CC', '').replace('/cc', '').strip()
        names = [n.strip() for n in emp_names_str.split('/') if n.strip()]
        for emp_name in names:
            grouped[emp_name].append(r)
            emp_lower = emp_name.lower()
            if emp_lower in USER_MENTIONS:
                mentions_to_tag.add(USER_MENTIONS[emp_lower])
                
    employees = sorted(list(grouped.keys()))
    msg_chunks = []
    
    header = f"{title}\n\n"
    header += f"{banner}\n\n"
    if mentions_to_tag:
        header += f"🔔 <b>Attention Team:</b> {' '.join(sorted(list(mentions_to_tag)))}\n"
    header += "--------------------------------------------------\n\n"
    
    current_chunk = header
    THEMES = ["🔴", "🔵", "🟢", "🟠", "🟣", "🟤", "⚫", "⚪"]
    
    for i, emp_name in enumerate(employees):
        theme_emoji = THEMES[i % len(THEMES)]
        issues = grouped[emp_name]
        mention = USER_MENTIONS.get(emp_name.lower(), "")
        emp_tag = f"{emp_name} ({mention})" if mention else emp_name
        
        part = f"{theme_emoji} <b>Assignee: {emp_tag}</b> <i>(Total: {len(issues)})</i>\n"
        part += "<blockquote>"
        
        for idx, iss in enumerate(issues):
            client_key = "Client's Name"
            client_name = iss.get(client_key, '') or 'N/A'
            
            assign_raw = iss.get('Assign Name', '')
            orig_names = [n.strip() for n in assign_raw.replace('/CC', '').replace('/cc', '').strip().split('/') if n.strip()]
            other_names = [n for n in orig_names if n.lower() != emp_name.lower() and n.lower() not in ['cc', 'cm']]
            if other_names:
                client_name += f" (+{','.join(other_names)})"
                
            note = iss.get('Special Notes', '') or 'N/A'
            note_lower = note.lower().strip()
            
            part += f"👤 <b>Client: {client_name}</b>\n"
            if note_lower and note_lower not in ['need to check', 'n/a']:
                part += f"🚨 <b>Note: {note}</b> 🚨\n"
            
            if idx < len(issues) - 1:
                part += "〰️〰️〰️〰️〰️〰️〰️〰️〰️\n"
                
        part += "</blockquote>\n\n"
        
        if len(current_chunk) + len(part) > 4000:
            msg_chunks.append(current_chunk)
            current_chunk = part
        else:
            current_chunk += part
            
    if current_chunk:
        msg_chunks.append(current_chunk)
        
    for g_id in group_chat_ids:
        for chunk in msg_chunks:
            try:
                await context.bot.send_message(chat_id=g_id, text=chunk, parse_mode='HTML', disable_web_page_preview=True)
            except Exception as e:
                print(f"Failed to send daily summary to {g_id}: {e}")

async def job_cc_summary_8am(context: ContextTypes.DEFAULT_TYPE):
    title = "🌅 <b>MORNING ISSUES ALERT (08:00 AM BD TIME)</b> 🌅"
    banner = "📢 <i>Good morning team! Please review and clear all your assigned issues for today.</i>"
    await send_cc_summary(context, title, banner)

async def job_cc_summary_3pm(context: ContextTypes.DEFAULT_TYPE):
    title = "☀️ <b>AFTERNOON ISSUES UPDATE (03:00 PM BD TIME)</b> ☀️"
    banner = "⚠️ <i>Attention team! The following issues are still pending. Please resolve them as soon as possible.</i>"
    await send_cc_summary(context, title, banner)

async def job_cc_summary_5pm(context: ContextTypes.DEFAULT_TYPE):
    title = "🌆 <b>END-OF-DAY FINAL ISSUES ALERT (05:00 PM BD TIME)</b> 🌆"
    banner = "🚨 <i>Final Reminder! The following issues are still pending. Everyone must clear all assigned issues before leaving the office today!</i>"
    await send_cc_summary(context, title, banner)

async def add_issue(update, context):
    if not context.args:
        await update.message.reply_text("Please provide at least one client name. Example: /addissue client1 client2")
        return
        
    url = "https://script.google.com/macros/s/AKfycbzGVBIT3jAHe8ZlFe4yv-aqpIOjYdUE6wyW4x0wWP1jrG9uE5NVub0wcT8uCAAME759/exec"
    results_msg = []
    
    for client_name in context.args:
        payload = {"action": "add", "clientName": client_name}
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0'})
        try:
            response = urllib.request.urlopen(req)
            result = response.read().decode('utf-8')
            if "Success" in result:
                results_msg.append(f"✅ Successfully added issue for {client_name}.")
            else:
                results_msg.append(f"❌ Failed to add {client_name}: {result}")
        except Exception as e:
            results_msg.append(f"❌ Error adding {client_name}: {e}")
            
    await update.message.reply_text("\n".join(results_msg))

async def remove_issue(update, context):
    if not context.args:
        await update.message.reply_text("Please provide at least one client name to remove. Example: /removeissue client1 client2")
        return
        
    url = "https://script.google.com/macros/s/AKfycbzGVBIT3jAHe8ZlFe4yv-aqpIOjYdUE6wyW4x0wWP1jrG9uE5NVub0wcT8uCAAME759/exec"
    results_msg = []
    
    for client_name in context.args:
        payload = {"action": "remove", "clientName": client_name}
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0'})
        try:
            response = urllib.request.urlopen(req)
            result = response.read().decode('utf-8')
            if "Success" in result:
                results_msg.append(f"✅ Successfully removed issue for {client_name}.")
            else:
                results_msg.append(f"❌ Failed to remove {client_name}: {result}")
        except Exception as e:
            results_msg.append(f"❌ Error removing {client_name}: {e}")
            
    await update.message.reply_text("\n".join(results_msg))



async def reply(update, context):
    check_and_save_group_chat(update)
    text = update.message.text.lower()

    if text.startswith('/'):
        # Ignore actual registered commands so they don't trigger name searches
        if text.startswith(('/start', '/setgroup', '/testwarning', '/issue', '/alerton', '/addissue', '/removeissue')):
            return
        # Strip the slash so it can be searched as a name
        text = text[1:]

    if text == "payment":
        for msg in PAYMENT_MSGS:
            await update.message.reply_text(msg)

    elif text == "followup":
        for msg in FOLLOWUP_MSGS:
            await update.message.reply_text(msg)

    elif text == "delivery":
        for msg in DELIVERY_MSGS:
            await update.message.reply_text(msg)

    elif text == "extend":
        for msg in EXTEND_MSGS:
            await update.message.reply_text(msg)

    else:
        if len(text) >= 2:
            results = search_projects(text)
            formatted_chunks = format_project_results(update.message.text, results)
            if formatted_chunks:
                for chunk in formatted_chunks:
                    await update.message.reply_text(chunk, disable_web_page_preview=True)
                return
                
        await update.message.reply_text("Command not found or no projects found for this name.")


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("setgroup", set_group))
app.add_handler(CommandHandler("testwarning", test_warning))
app.add_handler(CommandHandler("issue", handle_issue))
app.add_handler(CommandHandler("alerton", alerton))
app.add_handler(CommandHandler("addissue", add_issue))
app.add_handler(CommandHandler("removeissue", remove_issue))
app.add_handler(MessageHandler(filters.TEXT | filters.COMMAND, reply))

bd_timezone = timezone(timedelta(hours=6))
time_8am = time(hour=8, minute=0, tzinfo=bd_timezone)
time_3pm = time(hour=15, minute=0, tzinfo=bd_timezone)
time_5pm = time(hour=17, minute=0, tzinfo=bd_timezone)

# Daily 8:00 AM warning job
app.job_queue.run_daily(daily_warning_job, time=time_8am)

# Daily CC Summary Jobs at 8:00 AM, 3:00 PM, and 5:00 PM BD Time
app.job_queue.run_daily(job_cc_summary_8am, time=time_8am)
app.job_queue.run_daily(job_cc_summary_3pm, time=time_3pm)
app.job_queue.run_daily(job_cc_summary_5pm, time=time_5pm)

# Run instant issue checker every 30 seconds
app.job_queue.run_repeating(check_new_issues, interval=30, first=5)

if __name__ == "__main__":
    print("Bot Running...")
    app.run_polling()