#include <Adafruit_NeoPixel.h>

#define LED_PIN    9     
#define NUM_LEDS   6    
#define SLIDER_PIN 10    

int switchPins[4] = {7, 43, 8, 44};   
Adafruit_NeoPixel strip(NUM_LEDS, LED_PIN, NEO_GRB + NEO_KHZ800);

void setup() {
  Serial.begin(115200);
  for (int i = 0; i < 4; i++) {
    pinMode(switchPins[i], INPUT_PULLUP);  
  }
  strip.begin();
}

void loop() {
 
  int brightness = analogRead(SLIDER_PIN) / 16;
  strip.setBrightness(brightness);

  uint32_t color = strip.Color(0, 0, 0);               // off by default
  if (digitalRead(switchPins[0]) == LOW) color = strip.Color(255, 0, 0);   // SW1 = red
  if (digitalRead(switchPins[1]) == LOW) color = strip.Color(0, 255, 0);   // SW2 = green
  if (digitalRead(switchPins[2]) == LOW) color = strip.Color(0, 0, 255);   // SW3 = blue
  if (digitalRead(switchPins[3]) == LOW) color = strip.Color(255, 255, 255); // SW4 = white

  strip.fill(color);  
  strip.show();

  Serial.print("Brightness: ");
  Serial.println(brightness);

  delay(200);
}