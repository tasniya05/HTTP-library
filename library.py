import socket
import urllib.request

# check input 
def requestHandler(method, requestTarget, requestBody):
    # making sure a method and request target is entered 
    if method is None or requestTarget is None:
        print("error")

    # splitting the url into the base url and the additional path
    else:
        slash = requestTarget.split("/")
        url = slash[0]
        response(method, requestTarget, requestBody, url)

def response(method, requestTarget, requestBody, url):
    # create and connect 
    conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    conn.connect((url, 80))

    # formatting the request
    # "GET' 
    # 'DELETE'
    request = method + "\r\n" + requestTarget + "\r\n" + "/HTTP/1.0\r\n" 

    # formatiing for post and put (adding request body)
    if method == "POST" or method == "PUT":
        #'POST' - client is submitting information to the web server 
        # 'PUT' - Updates an existing resource.
        request = request + requestBody + "\r\n"

    conn.sendall(request.encode('utf-8'))

    # size of the page 
    link = "https://" + url

    with urllib.request.urlopen(link) as page:
        html_content = page.read()  # Read the entire response
        size_in_bytes = len(html_content)  # Get the size in bytes

    response = conn.recv(size_in_bytes)
    print(response.decode('utf-8'))

    conn.close()

requestHandler("GET","www.w3schools.com/python/python_strings.asp", None)

