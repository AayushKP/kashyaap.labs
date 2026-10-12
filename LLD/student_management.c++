#include<iostream>
#include <string>
using namespace std;

class Student{
    private:
    string name;
    int rollNo;
    int marks;

    public:
    Student(string n, int r, int m){
        name = n;
        rollNo = r;
        marks = m;
    }

    void display() {
        cout << "Name: " << name << endl;
        cout << "Roll Number: " << rollNo << endl;
        cout << "Marks: " << marks << endl;
    }
};

int main(){
    Student s1("Aayush",22,98);
    Student s2("Aisha",23,97);

    s1.display();
    s2.display();
}
