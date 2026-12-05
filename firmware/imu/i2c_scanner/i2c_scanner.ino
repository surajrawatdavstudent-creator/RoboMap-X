#include <Wire.h>

void setup() {
  Serial.begin(115200);
  Wire.begin();

  delay(1000);
  Serial.println();
  Serial.println("RoboMap X - I2C Scanner");
  Serial.println("Scanning for connected I2C devices...");
}

void loop() {
  byte address;
  byte error;
  int devicesFound = 0;

  for (address = 1; address < 127; address++) {
    Wire.beginTransmission(address);
    error = Wire.endTransmission();

    if (error == 0) {
      Serial.print("Device found at 0x");
      if (address < 16) {
        Serial.print("0");
      }
      Serial.println(address, HEX);
      devicesFound++;
    } else if (error == 4) {
      Serial.print("Unknown error at 0x");
      if (address < 16) {
        Serial.print("0");
      }
      Serial.println(address, HEX);
    }
  }

  if (devicesFound == 0) {
    Serial.println("No I2C devices found.");
  } else {
    Serial.print("Scan complete. Devices found: ");
    Serial.println(devicesFound);
  }

  Serial.println("---");
  delay(3000);
}
