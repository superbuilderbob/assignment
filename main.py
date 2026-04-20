import threading
from requestor import app as requestor_app
from replier import app as replier_app

def run_requestor():                                                                                                                                                                     
    requestor_app.run(host="localhost", port=10000)

def run_replier():                                                                                                                                                                     
    replier_app.run(host="localhost", port=20000)

def main():
    requestor_thread = threading.Thread(target=run_requestor, daemon=True)                                                                                                               
    replier_thread = threading.Thread(target=run_replier, daemon=True)                                                                                                                   
    requestor_thread.start()                                                                                                                                                             
    replier_thread.start()                                                                                                                                                               
    requestor_thread.join()                                                                                                                                                              
    replier_thread.join()     

if __name__ == "__main__":
    main()
