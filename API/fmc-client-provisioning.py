import requests
from getpass import getpass

BASE_URL = "https://fmc.example.com"

AUTH_URL = f"{BASE_URL}/api/fmc_platform/v1/auth/generatetoken"

PATHS = {
    "hosts": "/object/hosts",
    "networks": "/object/networks",
    "securityzones": "/object/securityzones",
    "nat": "/policy/ftdnatpolicies/REDACTED_UUID/manualnatrules", # NAT Policy hardcoded
    "categories": "/policy/accesspolicies/REDACTED_UUID/categories", # ACP hardcoded
    "acprules": "/policy/accesspolicies/REDACTED_UUID/accessrules", # ACP hardcoded
    "subint": "/devices/devicerecords/REDACTED_UUID/subinterfaces" # Device ID hardcoded
}

WORLD_ZONE_UUID = "REDACTED_UUID"

# AUTHENTICATION
def get_token():

    username = input("FMC username: ")
    password = getpass("FMC password: ")

    r = requests.post(
        AUTH_URL,
        auth=(username, password),
    )

    if r.status_code == 204:

        token = r.headers.get("X-auth-access-token")
        domain_uuid = r.headers.get("DOMAIN_UUID")

        if not token or not domain_uuid:
            print("Authentication response missing required headers.")
            return None, None

        print("\nAuthentication successful!")
        print(f"Domain UUID: {domain_uuid}")

        return token, domain_uuid

    else:
        print(f"\nAuthentication failed: {r.status_code}")
        print(r.text)
        return None, None

# GET CLIENT INFO
def get_client_info():

    ClientName = input("Client name: ")
    PrivateAddress = input("Private address for VM(e.g. 10.10.10.2): ")
    PrivateNetwork = input("Private network(e.g. 10.10.10.0/29): ")
    PublicAddress = input("Public address: ")
    VLAN = input("VLAN No.: ")
    GatewayIP = input("Gateway IP(e.g. 10.10.10.1): ")

    return ClientName, PrivateAddress, PrivateNetwork, PublicAddress, VLAN, GatewayIP

# BUILD OBJECT PAYLOADS
def build_payloads(ClientName, PrivateAddress, PrivateNetwork, PublicAddress):

    PrivatePayload = {
        "description": ClientName + " private IP",
        "name": ClientName + "-private",
        "type": "Host",
        "value": PrivateAddress
    }

    PublicPayload = {
        "description": ClientName + " public IP",
        "name": ClientName + "-public",
        "type": "Host",
        "value": PublicAddress
    }

    NetworkPayload = {
        "description": ClientName + " network",
        "name": ClientName + "-network",
        "overridable": False,
        "type": "Network",
        "value": PrivateNetwork
    }

    return PrivatePayload, PublicPayload, NetworkPayload

def build_zone_payload(ClientName):

    ZonePayload = {
        "interfaceMode": "ROUTED",
        "name": ClientName + "_Zone",
        "type": "SecurityZone"
    }

    return ZonePayload

# CREATE FMC OBJECTS
def create_object(partialURL, path, headers, payload):

    URL = partialURL + path

    r = requests.post(
        URL,
        headers=headers,
        json=payload,
    )

    try:
        response_data = r.json()
    except ValueError:
        response_data = r.text

    return r.status_code, response_data

# BUILD THE NAT PAYLOAD JSON
def build_nat_payload(ClientName, PRIVATE_HOST_UUID, PUBLIC_HOST_UUID, NEW_ZONE_UUID):

    NATPayload = {
        "description": ClientName + " outbound NAT",
        "destinationInterface": {
            "id": WORLD_ZONE_UUID,
            "type": "SecurityZone"
        },
        "enabled": True,
        "natType": "STATIC",
        "originalSource": {
            "id": PRIVATE_HOST_UUID,
            "type": "Host"
        },
        "sourceInterface": {
            "id": NEW_ZONE_UUID,
            "type": "SecurityZone"
        },
        "translatedSource": {
            "id": PUBLIC_HOST_UUID,
            "type": "Host"
        },
        "type": "FTDManualNatRule"
    }

    return NATPayload

# CREATE THE NAT
def create_nat(partialURL, path, headers, payload):

    URL = partialURL + path

    r = requests.post(
        URL,
        headers=headers,
        json=payload,
    )

    try:
        response_data = r.json()
    except ValueError:
        response_data = r.text

    return r.status_code, response_data

# BUILD PAYLOAD FOR ACP CATEGORY
def build_acp_category_payload(ClientName):
    CATEGORYpayload = {
        "name": ClientName,
        "type": "Category"
    }
    return CATEGORYpayload

# CREATE ACP CATEGORY
def create_category(partialURL, path, headers, payload):
    URL = partialURL + path

    r = requests.post(
        URL,
        headers=headers,
        json=payload,
    )
    try:
        response_data = r.json()
    except ValueError:
        response_data = r.text

    return r.status_code, response_data

# BUILD ACP RULE PAYLOADS - client2world and world2client
def build_acp_rules_payload(ClientName, PRIVATE_HOST_UUID, NEW_ZONE_UUID):

    client2worldPayload = {
        "action": "ALLOW",
        "enabled": True,
        "name": ClientName + "2world",
        "type": "AccessRule",
        "logBegin": False,
        "logEnd": True,
        "sendEventsToFMC": True,

        "sourceZones": {
            "objects": [
                {
                    "id": NEW_ZONE_UUID,
                    "type": "SecurityZone"
                }
            ]
        },

        "destinationZones": {
            "objects": [
                {
                    "id": WORLD_ZONE_UUID,
                    "type": "SecurityZone"
                }
            ]
        },

        "sourceNetworks": {
            "objects": [
                {
                    "id": PRIVATE_HOST_UUID,
                    "type": "Host"
                }
            ]
        }
    }

    world2clientPayload = {
        "action": "ALLOW",
        "enabled": True,
        "name": "world2" + ClientName,
        "type": "AccessRule",
        "logBegin": False,
        "logEnd": True,
        "sendEventsToFMC": True,

        "sourceZones": {
            "objects": [
                {
                    "id": WORLD_ZONE_UUID,
                    "type": "SecurityZone"
                }
            ]
        },

        "destinationZones": {
            "objects": [
                {
                    "id": NEW_ZONE_UUID,
                    "type": "SecurityZone"
                }
            ]
        },

        "destinationNetworks": {
            "objects": [
                {
                    "id": PRIVATE_HOST_UUID,
                    "type": "Host"
                }
            ]
        },

        "destinationPorts": {
            "objects": [
                {
                    "id": "REDACTED_UUID",
                    "name": "HTTP",
                    "type": "ProtocolPortObject"
                },
                {
                    "id": "REDACTED_UUID",
                    "name": "HTTPS",
                    "type": "ProtocolPortObject"
                }
            ]
        }
    }

    return client2worldPayload, world2clientPayload

# CREATE ACP RULES - client2world and world2client
def create_acp_rules(partialURL, path, headers, payload):
    URL = partialURL + path

    r = requests.post(
        URL,
        headers=headers,
        json=payload,
    )
    try:
        response_data = r.json()
    except ValueError:
        response_data = r.text

    return r.status_code, response_data

# BUILD SUBINT PAYLOAD
def build_subint_payload(ClientName, PrivateNetwork, NEW_ZONE_UUID, VLAN, GatewayIP):
    Netmask = PrivateNetwork.split("/")[1]
    subintPayload = {
        "name": "Ethernet1/3",# hardcoded - example port
        "type": "SubInterface",
        "ifname": ClientName + "-int",
        "enabled": True,
        "MTU": 1500,

        "subIntfId": int(VLAN),
        "vlanId": int(VLAN),

        "ipv4": {
            "static": {
                "address": GatewayIP,
                "netmask": Netmask
            }
        },

        "securityZone": {
            "id": NEW_ZONE_UUID,
            "type": "SecurityZone"
        }
    }
    return subintPayload

# CREATE SUBINT
def create_subint(partialURL, path, headers, payload):
    URL = partialURL + path
    r = requests.post(
        URL,
        headers=headers,
        json=payload,
    )
    try:
        response_data = r.json()
    except ValueError:
        response_data = r.text

    return r.status_code, response_data

# MAIN
def main():

    # Authenticate
    TOKEN, DOMAIN_UUID = get_token()

    if not TOKEN:
        print("Unable to authenticate. Exiting.")
        return

    # Build API URL
    partialURL = f"{BASE_URL}/api/fmc_config/v1/domain/{DOMAIN_UUID}"

    # Build headers
    headers = {
        "accept": "application/json",
        "Content-Type": "application/json",
        "X-auth-access-token": TOKEN
    }

    # Get client details
    ClientName, PrivateAddress, PrivateNetwork, PublicAddress, VLAN, GatewayIP = get_client_info()

    # Build payloads
    PrivatePayload, PublicPayload, NetworkPayload = build_payloads(
        ClientName,
        PrivateAddress,
        PrivateNetwork,
        PublicAddress
    )

    print("\n--- GENERATED PAYLOADS ---")

    print("\nPrivate Host:")
    print(PrivatePayload)

    print("\nPublic Host:")
    print(PublicPayload)

    print("\nNetwork:")
    print(NetworkPayload)

    # CREATE PRIVATE HOST OBJECT
    status, response = create_object(
        partialURL,
        PATHS["hosts"],
        headers,
        PrivatePayload
    )

    print("\n--- FMC API RESPONSE(Private) ---")
    print(f"HTTP Status: {status}")
    print(response)

    if status == 201:
        PRIVATE_HOST_UUID = response.get("id")
        print(f"Private Host UUID: {PRIVATE_HOST_UUID}")

    # CREATE PUBLIC HOST OBJECT
    status, response = create_object(
        partialURL,
        PATHS["hosts"],
        headers,
        PublicPayload
    )

    print("\n--- FMC API RESPONSE(Public) ---")
    print(f"HTTP Status: {status}")
    print(response)

    if status == 201:
        PUBLIC_HOST_UUID = response.get("id")
        print(f"Public Host UUID: {PUBLIC_HOST_UUID}")

    # CREATE NETWORK OBJECT
    status, response = create_object(
        partialURL,
        PATHS["networks"],
        headers,
        NetworkPayload
    )

    print("\n--- FMC API RESPONSE(Network) ---")
    print(f"HTTP Status: {status}")
    print(response)

    ZonePayload = build_zone_payload(ClientName)

    # CREATE SECURITY ZONE
    status, response = create_object(
        partialURL,
        PATHS["securityzones"],
        headers,
        ZonePayload
    )

    print("\n--- FMC API RESPONSE(Security Zone) ---")
    print(f"\nSecurity Zone: HTTP {status}")
    print(response)

    if status ==201:
        NEW_ZONE_UUID = response.get("id")
        print(f"New Zone UUID: {NEW_ZONE_UUID}")

    # BUILD NAT PAYLOAD
    NatPayload = build_nat_payload(
        ClientName,
        PRIVATE_HOST_UUID,
        PUBLIC_HOST_UUID,
        NEW_ZONE_UUID
    )

    # CREATE NAT RULE
    status, response = create_nat(
        partialURL,
        PATHS["nat"],
        headers,
        NatPayload
    )

    print("\n--- NAT API RESPONSE ---")
    print(f"HTTP Status: {status}")
    print(response)

    # BUILD CATEGORY PAYLOAD
    CATEGORYpayload = build_acp_category_payload(ClientName)

    # CREATE ACP CATEGORY - ACP UUID hardcoded for test FW
    CATEGORY_UUID = None

    status, response = create_category(
        partialURL,
        PATHS["categories"],
        headers,
        CATEGORYpayload
    )

    print("\n--- CATEGORY API RESPONSE ---")
    print(f"HTTP Status: {status}")
    print(response)

    if status ==201:
        CATEGORY_UUID = response.get("id")
        print(f"Category UUID: {CATEGORY_UUID}")


    # BUILD ACP RULE PAYLOADS
    client2worldPayload, world2clientPayload = build_acp_rules_payload(ClientName, PRIVATE_HOST_UUID, NEW_ZONE_UUID)

    # CREATE ACP RULE - client2world
    status, response = create_acp_rules(partialURL, PATHS["acprules"] + "?category=" + ClientName, headers, client2worldPayload)

    print("\n--- ACP RULE API RESPONSE(client2world) ---")
    print(f"HTTP Status: {status}")
    print(response)

    if status ==201:
        ACP_RULE_UUID1 = response.get("id")
        print(f"ACP Rule UUID: {ACP_RULE_UUID1}")

    # CREATE ACP RULE - world2client
    status, response = create_acp_rules(partialURL, PATHS["acprules"] + "?category=" + ClientName, headers, world2clientPayload)

    print("\n--- ACP RULE API RESPONSE(world2client) ---")
    print(f"HTTP Status: {status}")
    print(response)

    if status ==201:
        ACP_RULE_UUID2 = response.get("id")
        print(f"ACP Rule UUID: {ACP_RULE_UUID2}")


    # BUILD SUBINT PAYLOAD
    subintPayload = build_subint_payload(
        ClientName,
        PrivateNetwork,
        NEW_ZONE_UUID,
        VLAN,
        GatewayIP
    )

    # CREATE SUBINT
    status, response = create_subint(partialURL, PATHS["subint"], headers, subintPayload)
    print("\n--- SUB-INT API RESPONSE() ---")
    print(f"HTTP Status: {status}")
    print(response)

    if status ==201:
        SUBINT_UUID = response.get("id")
        print(f"Subint UUID: {SUBINT_UUID}")

if __name__ == "__main__":
    main()
  
