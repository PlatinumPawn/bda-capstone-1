from library import download_video
from library import read_video_urls
import time 
from multiprocessing import Pool
# NOTE: I made the assumption that for phase 5 that we were 
# supposed to only append the total sequential runtime 
# not the individual, I just print the individual file 
if __name__ == "__main__": 
    '''
    url = "https://www.youtube.com/watch?v=jNQXAC9IVRw"
    download_video(url)
    csv_path = "data/video_urls.csv"
    urls = read_video_urls(csv_path)
    
    start = time.perf_counter()
    for indiv_url in urls: 
        start = time.perf_counter()
        
        download_video(indiv_url)
    
        end = time.perf_counter()
        elapsed = end - start
        print(f"the time of {url} was {elapsed}")
        
    end = time.perf_counter()
    elapsed = end - start
    serial_time = round(elapsed, 2)
    print(f"Serial execution: {serial_time:.2f}")

    md_path = "reports/sequential_report.md"
    with open(md_path, "a") as file:
        file.write(f" {serial_time:.2f}")
'''
    csv_path = "data/video_urls.csv"
    urls = read_video_urls(csv_path)
    print(urls)
    start = time.perf_counter()
    with Pool() as pool:
        results = pool.map(download_video, urls)
    end = time.perf_counter()
    elapsed = end - start
    parallel_time = round(elapsed, 2)
    print(f"Parallel execution: {parallel_time:.2f}")
    