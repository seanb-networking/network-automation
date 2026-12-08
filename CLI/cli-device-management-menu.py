from time import sleep
from netmiko import ConnectHandler
from getpass import getpass
from netmiko.exceptions import NetmikoAuthenticationException

# Passwords - to be filled by getpass
passwd = None
nexussw = None
coresw = None
fpfw = None

active= None

CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"
YELLOW = "\033[93m"

mgt01 = {
    "device_type": "cisco_ios",
    "host": "mgt01.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
mgt02 = {
    "device_type": "cisco_ios",
    "host": "mgt02.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
mgt03 = {
    "device_type": "cisco_ios",
    "host": "mgt03.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
mgt04 = {
    "device_type": "cisco_ios",
    "host": "mgt04.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
mgt05 = {
    "device_type": "cisco_ios",
    "host": "mgt05.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
dmz00 = {
    "device_type": "cisco_ios_telnet",
    "host": "dmz00.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
dmz01 = {
    "device_type": "cisco_ios",
    "host": "dmz01.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
dmz02 = {
    "device_type": "cisco_ios",
    "host": "dmz02.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
nexussw01 = {
    "device_type": "cisco_nxos",
    "host": "nexussw01.example.domain",
    "username": "yourUser",
    "password": nexussw,
    "secret": nexussw,
}
nexussw02 = {
    "device_type": "cisco_nxos",
    "host": "nexussw02.example.domain",
    "username": "yourUser",
    "password": nexussw,
    "secret": nexussw,
}
sansw01 = {
    "device_type": "cisco_ios",
    "host": "sansw01.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
sansw02 = {
    "device_type": "cisco_ios",
    "host": "sansw02.example.domain",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
lan01 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.0.2.10",
    "username": "yourUser",
    "password": passwd,
    "secret": passwd,
}
coresw01 = {
    "device_type": "cisco_ios",
    "host": "coresw01.example.domain",
    "username": "yourUser",
    "password": coresw,
    "secret": coresw,
}
coresw02 = {
    "device_type": "cisco_ios",
    "host": "coresw02.example.domain",
    "username": "yourUser",
    "password": coresw,
    "secret": coresw,
}
fpfw1 = {
    "device_type": "cisco_ftd",
    "host": "fpfw1.example.domain",
    "username": "admin",
    "password": fpfw,
    "secret": fpfw,
}
fpfw2 = {
    "device_type": "cisco_ftd",
    "host": "fpfw2.example.domain",
    "username": "admin",
    "password": fpfw,
    "secret": fpfw,
}

# Defs
def check_passwords(device, password_type):
    global passwd, nexussw, coresw, fpfw

    while True:
        try:
            net_connect = ConnectHandler(**device)
            #net_connect.enable()
            net_connect.disconnect()
            print(f"[OK] {password_type} password")
            break

        except NetmikoAuthenticationException:
            print(f"Incorrect password for {password_type} password")

            if password_type == "usual":
                passwd = getpass("Usual PW: ")
                for device in (mgt01, mgt02, mgt03, mgt04, mgt05,
                               dmz00, dmz01, dmz02, sansw01, sansw02,
                               lan01):
                    device["password"] = device["secret"] = passwd
            elif password_type == "nexussw":
                nexussw = getpass("nexussw PW: ")
                for device in (nexussw01, nexussw02):
                    device["password"] = device["secret"] = nexussw
            elif password_type == "coresw":
                coresw = getpass("coresw PW: ")
                for device in (coresw01, coresw02):
                    device["password"] = device["secret"] = coresw
            else:
                fpfw = getpass("FPFW PW: ")
                for device in (fpfw1, fpfw2):
                    device["password"] = device["secret"] = fpfw


def get_passwords(password_type):
    global passwd, nexussw, coresw, fpfw

    if password_type == "usual":
        passwd = getpass("Usual PW: ")
    elif password_type == "nexussw":
        nexussw = getpass("nexussw PW: ")
    elif password_type == "coresw":
        coresw = getpass("coresw PW: ")
    else:
        fpfw = getpass("FPFW PW: ")

    for device in (mgt01, mgt02, mgt03, mgt04, mgt05,
                   dmz00, dmz01, dmz02, sansw01, sansw02,
                   lan01):
        device["password"] = device["secret"] = passwd

    for device in (nexussw01, nexussw02):
        device["password"] = device["secret"] = nexussw

    for device in (coresw01, coresw02):
        device["password"] = device["secret"] = coresw

    for device in (fpfw1, fpfw2):
        device["password"] = device["secret"] = fpfw

def tftp_bups():
    get_passwords("usual")
    get_passwords("nexussw")
    get_passwords("coresw")

    check_passwords(mgt05, "usual")
    check_passwords(nexussw01, "nexussw")
    check_passwords(coresw01, "coresw")

    for device in (mgt01, mgt02, mgt03, mgt04, mgt05,
                   dmz00, dmz01, dmz02, sansw01, sansw02, lan01, coresw01, coresw02, nexussw01, nexussw02):
        net_connect = ConnectHandler(**device)
        print(net_connect.find_prompt())
        net_connect.enable()

        data = ""
        commands = [
            "wn",
            "\n",
            "\n",
        ]
        for cmd in commands:
            data += net_connect.send_command_timing(
                cmd,
                strip_command=False,
                strip_prompt=False
            )
        print(data)
        print(net_connect.save_config())
        print("-" * 100)
        print("-" * 100)
        net_connect.disconnect()

def create_vlan():
    get_passwords("usual")
    get_passwords("nexussw")

    check_passwords(dmz02, "usual")
    check_passwords(nexussw01, "nexussw")

    # PART 1
    VLAN = input("VLAN Number: ")
    VLANname = input("VLAN Name: ")

    VLAN_CMD = ["vlan " + VLAN, "name " + VLANname]

    for device in (dmz00, dmz01, dmz02, nexussw01, nexussw02):
        net_connect = ConnectHandler(**device)
        print(net_connect.find_prompt())
        net_connect.enable()
        print(".....")
        print("Executing Command")
        print(".....")

        net_connect.send_config_set(VLAN_CMD)

        net_connect.disconnect()

    print("\nVLANs added to DMZ switches")
    printCheck = input("Print Trunk ports for each DMZ switch?(y/n): ")
    printCheck = printCheck.lower()
    if printCheck == "y":
        for device in (dmz00, dmz01, dmz02, nexussw01, nexussw02):
            net_connect = ConnectHandler(**device)
            print(net_connect.find_prompt())
            net_connect.enable()
            print(".....")
            print("Trunk interfaces for " + device["host"])
            print(net_connect.send_command("show int statu | i trunk"))
            print(".....")
            applyCheck = input("Apply new VLAN to trunk ports?(y/n): ")
            applyCheck = applyCheck.lower()

            if applyCheck == "y":
                ports = input("\nSelect port(s) to add VLAN to(comma separated): ")
                selected_ports = [p.strip() for p in ports.split(",") if p.strip()]

                for port in selected_ports:
                    add2trunk = ["int " + port, "switchport trunk allowed vlan add " + VLAN]
                    print("\n Commands: ", add2trunk)
                    sendCommandCheck = input("Send this command?(y/n): ")
                    sendCommandCheck = sendCommandCheck.lower()
                    if sendCommandCheck == "y":
                        print(net_connect.send_config_set(add2trunk))

    print("End of Script")

def show_commands():
    print("Not yet ready")

def fpfw_menu():
    get_passwords("fpfw")
    check_passwords(fpfw1, "fpfw")
    def check_active():
        global active

        net_connect = ConnectHandler(**fpfw2)
        priSecInfo = net_connect.send_command('show failover | include host')
        net_connect.disconnect()
        if 'This host: Secondary - Active' in priSecInfo:
            # print("FPFW2 is ACTIVE")
            active = "fpfw2"
        else:
            # print("FPFW1 is ACTIVE")
            active = "fpfw1"

    check_active()
    print("Active node: " + active)
    while True:
        print("\n================================")
        print(f"     {CYAN}{BOLD}FPFW - Command Options{RESET}")
        print("================================")
        print("[1] Show active gateway")
        print("[2] Show ARP")
        print("[3] Clear ARP")
        print("[4] Show service-policy information")
        print("[5] Show NATs")
        print("[6] Exit")

        choice = input("\nSelect an option: ")

        net_connect = ConnectHandler(**globals()[active])

        if choice == "1":
            print(net_connect.send_command("show route | include 0.0.0.0"))
            input("Enter to continue...")

        elif choice == "2":
            print(net_connect.send_command("show arp"))
            input("Enter to continue...")

        elif choice == "3":
            print(net_connect.send_command("clear arp"))
            print(f"{yellow}{BOLD}ARP Cleared!{RESET}")
            input("Enter to continue...")

        elif choice == "4":
            print(net_connect.send_command("show service-policy"))
            input("Enter to continue...")

        elif choice == "5":
            print(net_connect.send_command("show nat detail"))
            input("Enter to continue...")

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid selection. Try again.")


def get_interfaces():
    get_passwords("usual")
    get_passwords("nexussw")
    get_passwords("coresw")

    check_passwords(mgt05, "usual")
    check_passwords(nexussw01, "nexussw")
    check_passwords(coresw01, "coresw")

    # PART 1
    for device in (dmz00,
                   dmz01,
                   dmz02,
                   nexussw01,
                   nexussw02,
                   mgt01,
                   mgt02,
                   mgt03,
                   mgt04,
                   mgt05,
                   sansw01,
                   sansw02,
                   lan01):
        net_connect = ConnectHandler(**device)
        print(f"\n{CYAN}{BOLD}{net_connect.find_prompt()}{RESET}")
        net_connect.enable()
        print("Executing Command")
        print("-"*120)

        port_output = net_connect.send_command("sh int statu")
        print(port_output)
        print("-" * 120)
        net_connect.disconnect()
        input(f"\n{YELLOW}Press ENTER for next device...{RESET}")

    print("End of Script")

def main_menu():
    while True:
        print("\n================================")
        print(f"     {CYAN}{BOLD}CIS Network Automation{RESET}")
        print("================================")
        print("[1] Run TFTP backups")
        print("[2] Create new VLAN")
        print("[3] Run show commands")
        print("[4] Get interface descriptions")
        print("[5] FPFW Command Menu")
        print("[6] Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            tftp_bups()

        elif choice == "2":
                create_vlan()

        elif choice == "3":
            show_commands()

        elif choice == "4":
            get_interfaces()

        elif choice == "5":
            fpfw_menu()

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid selection. Try again.")

# START SCRIPT
main_menu()
