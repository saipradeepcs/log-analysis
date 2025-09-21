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

if __name__ == "__main__":
    # file_path = "another_log.log"
    # avg_response_time = get_avg_response_time(file_path)
    # print(f"Average Response Time: {avg_response_time}")
    file_path = "status_codes.log"
    status_code_counts = count_status_codes(file_path)
    print(f"Status Code Counts:{status_code_counts}" )


    #Question: Find processes using more than 20% CPU and display them with their memory usage.
    #awk -F'[]:%[]' '/CPU/ && $4 > 20 {print "Process: " $11 ", CPU: " $4 "%, Memory: " $6}' process.log

    #awk '/SRC=192.168.1.100/ {split($3, src, "="); split($4, dst, "="); split($8, bytes, "="); 

#Question: Calculate the total bytes of traffic sent from IP 192.168.1.100, grouped by destination.
#awk '/SRC=192.168.1.100/ {split($3, src, "="); split($4, dst, "="); split($8, bytes, "="); 
#total[dst[2]] += bytes[2]} 
#END {for (destination in total) print "Destination: " destination ", Total bytes: " total[destination]}' network.log