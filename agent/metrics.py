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


