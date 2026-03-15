from notion_client import Client
import os
from dotenv import load_dotenv
from browser_agent import search_google, search_amazon

load_dotenv()

token = os.getenv("NOTION_TOKEN")
page_id = os.getenv("NOTION_PAGE_ID")

notion = Client(auth=token)

response = notion.blocks.children.list(page_id)

print("Tasks from Notion:")

for block in response["results"]:
    if block["type"] == "paragraph":
        text = block["paragraph"]["rich_text"]

        if text:
            task = text[0]["plain_text"]

            print("-", task)

            # Google search automation
            if "search google" in task.lower():
                query = task.lower().replace("search google", "").strip()
                search_google(query)

            # Amazon search automation
            elif "search amazon" in task.lower():
                product = task.lower().replace("search amazon", "").strip()
                search_amazon(product)