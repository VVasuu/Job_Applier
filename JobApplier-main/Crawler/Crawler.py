import asyncio
import json
from playwright.async_api import async_playwright
from typing import Optional

class Crawler:
    def __init__(self):
        self.page: Optional[any] = None
        self.browser: Optional[any] = None
        self.playwright = None

    async def init_browser(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=False)
        self.page = await self.browser.new_page()

    async def close(self):
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()

    async def load_session(self, name:str):
        if not self.browser:
            raise Exception("Browser not initialized. Call init_browser() first.")
        
        try:
            with open(f"{name}-session.json", "r") as f:
                session_data = json.load(f)
            await self.page.context.storage_state(path=f"{name}-session.json")
            print(f"{name} session loaded successfully!")
        except Exception as e:
            print(f"Error loading session: {e}")

    async def save_session(self, name: str):
        if not self.page:
            raise Exception("Browser not initialized. Call init_browser() first.")
        
        try:
            session_data = await self.page.context.storage_state()
            with open(f"{name}-session.json", "w") as f:
                json.dump(session_data, f, indent=2)
            print("Page session saved successfully!")
        except Exception as e:
            print(f"Error saving session: {e}")
    
    async def click_element(self, searchTags):
        try:
            await self.page.click(searchTags)
            return searchTags
        except Exception as e:
            print(f"Error clicking element: {e}")
    
    async def fill_input(self, searchTags, value):
        try:
            await self.page.fill(searchTags, value)
            return value
        except Exception as e:
            print(f"Error filling input: {e}")

    async def press_key(self, key_code: str):
        try:
            await self.page.keyboard.press(key_code)
        except Exception as e:
            print(f"Error pressing key {key_code}: {e}")
   
    async def find_elements(self, selectors: list[str]) -> list[str]:
        result = []
        
        for selector in selectors:
            print(f"Querying selector: {selector}")
            
            extracted = await self.page.evaluate("""(sel) => {
                return Array.from(document.querySelectorAll(sel)).map((el) => {
                    if (el instanceof HTMLAnchorElement) {
                        return el.href;
                    } else if (el instanceof HTMLInputElement) {
                        return el.outerHTML;
                    } else {
                        return el.outerHTML;
                    }
                });
            }""", selector)
            
            result.extend(extracted)
        
        return result
    
    async def get_current_url(self) -> str:
        try:
            return self.page.url
        except Exception as e:
            print(f"Error getting current URL: {e}")
            return ""

    async def goto(self, url):
        try:
            await self.page.goto(url)
            return url
        except Exception as e:
            print(f"Error navigating to {url}: {e}")
            raise

    async def wait_for_page(self):
        try:
            await self.page.wait_for_load_state('networkidle')
        except Exception as e:
            print(f"Error waiting for page: {e}")

# Create a global crawler instance without async initialization
crawler = Crawler()

async def init_crawler():
    
        await crawler.init_browser()
        # await main()

async def main():
    await crawler.goto('https://www.ycombinator.com/')
    print(await crawler.find_elements(['a']))





    

