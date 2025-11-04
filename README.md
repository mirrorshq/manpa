# manpa

#### 介绍


https://github.com/luanxiangming/spider





https://stackoverflow.com/questions/34222412/load-chrome-extension-using-selenium
https://stackoverflow.com/questions/50443955/how-to-load-extension-within-chrome-driver-in-selenium-with-python/50446602#50446602
https://stackoverflow.com/questions/54754945/how-to-install-extension-permanently-in-geckodriver/54807581#54807581



chrome_options = Options()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--start-maximized')
chrome_options.add_argument('--start-fullscreen')
chrome_options.add_argument('--single-process')
chrome_options.add_argument('--disable-dev-shm-usage')
chrome_options.add_argument('--disk-cache-size-0')

driver = webdriver.Chrome(
    options=chrome_options, 
    service=Service(ChromeDriverManager().install()),
    seleniumwire_options={'request_storage_base_dir': '/tmp'}
)


selenium.common.exceptions.WebDriverException: Message: disconnected: received Inspector.detached event
when len(self._driver.window_handles)


https://medium.com/@lopezm.didac/how-to-use-selenium-and-playwright-at-the-same-time-without-pain-07881aaab18d
selenium launch, playwright connect

https://github.com/browserbase/stagehand-python
llama3.3:70b

https://github.com/browser-use/browser-use-python
agent = Agent.from_playwright_page(page, llm=your_llm)
await agent.run("Extract all product titles on this page")

use vllm (skyvern, but it can't cooperate with code)
