import ipaddress

NETWORK_MAP = {
    "Autlan": ipaddress.ip_network("11.47.14.0/24"),
    "Almacen": ipaddress.ip_network("172.16.135.0/24"),
    "Casimiro Castillo": ipaddress.ip_network("11.51.14.0/24"),
    "Careyes": ipaddress.ip_network("172.18.89.0/24"),
}

def get_location(ip):
    ip_obj = ipaddress.ip_address(ip)

    for name, network in NETWORK_MAP.items():
        if ip_obj in network:
            return name

    return "Unknown"