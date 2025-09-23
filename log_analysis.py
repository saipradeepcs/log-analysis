import re
def get_avg_response_time(file_path):
    with open(file_path, 'r') as f:
        lines = f.readlines()
        cur_sum=0
        lc = 0
        # total_lines = len(lines)
        try:
            for line in lines:
                cur_sum += float(line.split(" ")[10])
                lc +=1
        except IndexError as e:
            print(f"Error processing line: {line}. Error: {e}")
            
    return cur_sum/lc



def count_status_codes(file_path):
    status_codes = {}
    with open(file_path, 'r') as f:
        lines = f.readlines()
        for line in lines:
            try:
                status_code = line.split(" ")[8]
                if status_code in status_codes:
                    status_codes[status_code] += 1
                else:
                    status_codes[status_code] = 1
                # print(status_codes)
            except IndexError as e:
                print(f"Error processing line: {line}. Error: {e}")
    return status_codes

def find_expensive_processes(file_path, cpu_threshold):
    regex = re.compile(r'(?P<DateTime>\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+\[PID:(?P<PID>\d+)\]\s+\[CPU:(?P<CPU>\d+)%\]\s+\[MEM:(?P<MEM>\d+MB)\]\s+Process:\s+(?P<Process>\w+)')
    expensive_processes = []
    matched_dict = {}
    with open(file_path, 'r') as f:
        for line in f:
            match = regex.match(line)
            # match = regex.search(line)

            if match:
                matched_dict = match.groupdict()
                cpu_usage = int(matched_dict['CPU'])
                mem_usage = matched_dict['MEM']
                if cpu_usage > cpu_threshold:
                    expensive_processes.append(f'Process: {matched_dict['Process']}, cpu: {cpu_usage}%, mem: {mem_usage}')
    return expensive_processes

def calculate_total_byes(file_path, src_ip):
    regex=re.compile(r'(?P<DateTime>\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+SRC=(?P<src_ip>\d+\.\d+\.\d+\.\d+)\s+DST=(?P<dst_ip>\d+\.\d+\.\d+\.\d+)\s+PROTO=(?P<protocol>\w+)\s+SPT=\d+\s+DPT=\d+\s+BYTES=(?P<bytes>\d+)')
    with open(file_path,'r') as f:
        total_bytes = {}
        for line in f:
            match = regex.match(line)
            if match:
                matched_dict = match.groupdict()
                if matched_dict['src_ip'] == src_ip:
                    if matched_dict['dst_ip'] in total_bytes:
                        total_bytes[matched_dict['dst_ip']] += int(matched_dict['bytes'])
                    else:
                        total_bytes[matched_dict['dst_ip']] = int(matched_dict['bytes'])
    return total_bytes
if __name__ == "__main__":
    # file_path = "another_log.log"
    # avg_response_time = get_avg_response_time(file_path)
    # print(f"Average Response Time: {avg_response_time}")
    # file_path = "status_codes.log"
    # status_code_counts = count_status_codes(file_path)
    # print(f"Status Code Counts:{status_code_counts}" )
    # file_path = "cpu_process.log"
    # print(find_expensive_processes(file_path, 5))
    file_path = "network_traffic.log"
    print(calculate_total_byes(file_path, '192.168.1.100'))
    for k,v in calculate_total_byes(file_path, '192.168.1.100').items():
        print(f"Destination: {k}, Total bytes: {v}")

    #Question: Find processes using more than 20% CPU and display them with their memory usage.
    #awk -F'[]:%[]' '/CPU/ && $4 > 20 {print "Process: " $11 ", CPU: " $4 "%, Memory: " $6}' process.log

    #awk '/SRC=192.168.1.100/ {split($3, src, "="); split($4, dst, "="); split($8, bytes, "="); 

#Question: Calculate the total bytes of traffic sent from IP 192.168.1.100, grouped by destination.
#awk '/SRC=192.168.1.100/ {split($3, src, "="); split($4, dst, "="); split($8, bytes, "="); 
#total[dst[2]] += bytes[2]} 
#END {for (destination in total) print "Destination: " destination ", Total bytes: " total[destination]}' network.log




