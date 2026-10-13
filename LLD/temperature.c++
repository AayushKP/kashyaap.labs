#include<iostream>
using namespace std;

class Temperature{
    private:
        double celsius_t;

    public:
        Temperature(double temp){
            celsius_t = temp;
        }

        void setCelsius(double value){
            if(value< -273.15){
                cout<<"Temperature below absolute 0 not accepted"<<endl;
                return;
            }
            celsius_t = value;
        }

        double getCelsius(){
            return celsius_t;
        }
};

int main(){
    Temperature T1(45.33);

    T1.setCelsius(-289.2);
    T1.setCelsius(2.22);

    double temp = T1.getCelsius();
    cout<<temp;

}