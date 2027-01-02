import time
import psutil 

def get_cpu_metrics():
    return {'physical_core_count': psutil.cpu_count(logical=False),
            'logical_core_count': psutil.cpu_count(logical=True),
            'cpu_utilisation_percentage': psutil.cpu_percent(interval=1)
            }

def get_memory_metrics():
    memory = psutil.virtual_memory()

    return {'total_memory_bytes': memory.total,
            'available_memory_bytes': memory.available,
            'used_memory_bytes': memory.used, 
            'memory_utilisation_percentage_bytes': memory.percent
            }

def get_disk_metrics(path='/'):
    disk = psutil.disk_usage(path)

    return {'total_disk_bytes': disk.total,
            'used_disk_bytes': disk.used,
            'free_disk_bytes': disk.free,
            'disk_utilisation_percentage': disk.percent}

def get_network_metrics(interval=1.0, ignore_interfaces=('lo',)):
    t1 = time.monotonic()
    stats1 = psutil.net_io_counters(pernic=True, nowrap=True)

    time.sleep(interval)

    t2 = time.monotonic()
    stats2 = psutil.net_io_counters(pernic=True, nowrap=True)

    # Use actual elapsed time to account for scheduling delays.
    elapsed = t2 - t1 

    network_info = {
        'total_bytes_sent': 0,
        'total_bytes_received': 0,
        'total_packets_sent': 0,
        'total_packets_received': 0,
        'download_bps': 0.0,
        'upload_bps': 0.0,
        'packets_sent_ps': 0.0,
        'packets_recv_ps': 0.0,
    }

    # Aggregate network metrics across interfaces present in both snapshots,
    # excluding unwanted interfaces to avoid double-counting traffic.
    for nic, s2 in stats2.items():
        if nic in ignore_interfaces or nic not in stats1:
            continue

        s1 = stats1[nic]

        network_info['total_bytes_sent'] += s2.bytes_sent
        network_info['total_bytes_received'] += s2.bytes_recv
        network_info['total_packets_sent'] += s2.packets_sent
        network_info['total_packets_received'] += s2.packets_recv

        network_info['download_bps'] += ((s2.bytes_recv - s1.bytes_recv) / elapsed) * 8
        network_info['upload_bps'] += ((s2.bytes_sent - s1.bytes_sent) / elapsed) * 8
        network_info['packets_sent_ps'] += (s2.packets_sent - s1.packets_sent) / elapsed
        network_info['packets_recv_ps'] += (s2.packets_recv - s1.packets_recv) / elapsed

    return network_info






