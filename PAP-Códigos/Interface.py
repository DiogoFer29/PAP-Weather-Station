import socket

UDP_IP = "0.0.0.0"
UDP_PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

print(f"Listening on UDP {UDP_IP}:{UDP_PORT}")

try:
    while True:
        data, addr = sock.recvfrom(1024) 
        message = data.decode('utf-8')
        print(f"Received from {addr}: {message}")
        
        try:
            parts = message.split(';')
            temp = float(parts[0].split(':')[1])
            hum = float(parts[1].split(':')[1])
            print(f"Temperature: {temp} C  |  Humidity: {hum} %")
        except Exception as e:
            print(f"Error parsing message: {message} -> {e}")

except KeyboardInterrupt:
    print("Shutting down server...")
finally:
    sock.close()