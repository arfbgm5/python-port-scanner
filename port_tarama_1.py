import socket #Ağ bağlantısı kurmak için 
import threading #Aynı anda birden fazla ama için 


#portu tarayan fonksiyon
def tarama(ip, port):
    try:
        s =socket.socket(socket.AF_INET, socket.SOCK_STREAM) #socket.socket() = TCP bağlantısı açar 
        s.settimeout(0.5)# Her bağlantı için bekleme süresi
        sonuc =s.connect_ex((ip, port))
        if sonuc == 0:
            print(f"[+] Açık port bulundu: {port}")
        elif sonuc !=0:
            print(f"[-] Port {port} kapalı")
        s.close()
    except:
        pass

ip=input("Lütfen  ip adresini girin :")
start_port=int(input("Lütfen başlangiç portunu girin. "))
end_port=int(input("Lütfen bitiş portunu girin."))

print(f"\n{ip} adresinde {start_port}-{end_port} portlari arasinda tarama başlatiliyor...\n")


for port in range(start_port, end_port + 1):
   thread =threading.Thread(target=tarama, args=(ip, port))
   thread.start()