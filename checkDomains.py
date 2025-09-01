from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time, sys

def driver_chrome():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-blink-features")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    driver_chrome = webdriver.Chrome(options=chrome_options)

    return driver_chrome

def ListIP(base:str):
    list_ip = []
    with open(base, 'r') as file:
        for line in file.readlines():
            ip = line.strip()
            if ip not in list_ip:list_ip.append(ip)

    return list_ip
    

def parserPage(driver):
    try:
        status_list = []
        name_list = []
        table = driver.find_element(By.CLASS_NAME, 'table.table-striped.table-bordered.table-condensed.tool-result-table')
        for status in table.find_elements(By.CLASS_NAME, 'table-column-Status'):
            status_list.append(status.text.strip())
        for name in table.find_elements(By.CLASS_NAME, 'table-column-Name'):
            name_list.append(name.text.strip())
        
        count_status = 0

        for status, name in zip(status_list, name_list):    
            if status != "OK" and status != "TIMEOUT":
                count_status+=1
                print(
                        f"-------------------------\n"
                        f"| {status} | {name}\t|\n"
                        f"-------------------------"
                        )

        if count_status == 0:
            return "OK"
        if count_status != 0:
            return "SPAM"
    except Exception as err:print(f"Error: {err}")


def initCheck(ip:str, driver:str):
    url = f"https://mxtoolbox.com/SuperTool.aspx?action=blacklist%3a{ip}&run=toolpage"
    driver.get(url)
    time.sleep(5)
    status = parserPage(driver)
    return status

def chechBlackList():
    divide = "-"*50
    params = sys.argv
    if len(params) > 1:
        
        driver = driver_chrome()

        base_ip = params[1]
        list_ip = ListIP(base=base_ip)

        number_ip = 0
        for ip in list_ip:
            number_ip+=1
            print(f"[{number_ip}] {ip}")

            status = initCheck(ip=ip, driver=driver)
            if status == "OK":
                print(f"IP {ip} - OK")
            if status == "SPAM":
                print(f"\nIP: {ip} - SPAM")

            print(f"{divide}\n")

        
    else:
        print("Добавь файл с ip адресами")
        sys.exit()

try:
    chechBlackList()
except KeyboardInterrupt:
    print('\nExit...')
