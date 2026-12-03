// ESP32 Arduino: transmissao de dados SINTETICOS. Sem leitura de sensores.
#include <WiFi.h>
#include <HTTPClient.h>
const char* ssid="CONFIGURE_WIFI";
const char* password="CONFIGURE_SENHA";
const char* endpoint="http://192.168.1.100:8000/readings";
void setup(){Serial.begin(115200);WiFi.begin(ssid,password);}
void loop(){
 if(WiFi.status()==WL_CONNECTED){
 HTTPClient http;http.begin(endpoint);http.addHeader("Content-Type","application/json");
 int code=http.POST("{\"site\":\"ESP32 bancada\",\"ph\":7.2,\"ntu\":2.1,\"temp\":26,\"ec\":250,\"source\":\"simulado\"}");
 Serial.println(code);http.end();
 }else{Serial.println("Sem rede; envio nao realizado");}
 delay(30000);
}
