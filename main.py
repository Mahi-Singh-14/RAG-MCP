import os
import httpx
from openpyxl import Workbook
from mcp.server.fastmcp import FastMCP

Serp_API = os.getenv("Serp_API")
mcp = FastMCP("linkedin-fetcher")

def search_linkedin_profile(name):
    url = "https://google.serper.dev/search"
    headers = {"X-API-KEY": Serp_API}
    payload = {"q": f"{name} site:linkedin.com/in"}
    response = httpx.post(url, json=payload, headers=headers)
    data = response.json()
    links = [r["link"] for r in data.get("organic", []) if "linkedin.com/in" in r["link"]]
    return links

def write_to_excel(profiles, filename="linkedin_profiles.xlsx"):
    wb = Workbook()
    ws = wb.active
    ws.append(["Name", "LinkedIn URL", "Email"])
    for profile in profiles:
        ws.append([profile["name"], profile["url"], profile.get("email", "")])
    wb.save(filename)

@mcp.tool()
def fetch_linkedin(name: str):
    links = search_linkedin_profile(name)
    profiles = [{"name": name, "url": links[0] if links else "", "email": "not_found@example.com"}]
    write_to_excel(profiles)
    return {"profiles": profiles}

if __name__ == "__main__":
    mcp.run(transport="stdio")