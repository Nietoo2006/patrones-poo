// Singleton.cpp
// Patron Singleton: garantiza una unica instancia global
// Practica Semana 4-5 - UNAP 2026-I
// Curso: Lenguajes de Programacion Orientada a Objetos II
// Docente: MG. Aldo Hernan Zanabria Galvez

#include <iostream>
#include <string>
using namespace std;

class Config {
private:
    static Config* instance;   // Unica instancia estatica
    string dbHost;
    int    dbPort;
    string appName;

    // Constructor privado: impide instanciacion externa
    Config() : dbHost("localhost"), dbPort(5432), appName("MiApp") {}

public:
    // Metodo de acceso global
    static Config* getInstance() {
        if (!instance)
            instance = new Config();
        return instance;
    }

    string getDbHost()  const { return dbHost; }
    int    getDbPort()  const { return dbPort; }
    string getAppName() const { return appName; }
    void   setDbPort(int p)   { dbPort = p; }

    void showConfig() const {
        cout << "=== Configuracion Global ===" << endl;
        cout << "App:  " << appName << endl;
        cout << "Host: " << dbHost  << endl;
        cout << "Port: " << dbPort  << endl;
    }

    // Evitar copias (C++11)
    Config(const Config&)            = delete;
    Config& operator=(const Config&) = delete;
};

// Inicializacion del miembro estatico
Config* Config::instance = nullptr;

int main() {
    Config* cfg1 = Config::getInstance();
    Config* cfg2 = Config::getInstance();

    cfg1->showConfig();
    cfg1->setDbPort(3306);  // Modificar a traves de cfg1

    cout << "\nPuerto leido desde cfg2: " << cfg2->getDbPort() << endl;
    cout << "Son la misma instancia? "
         << (cfg1 == cfg2 ? "SI - Singleton confirmado" : "NO") << endl;

    return 0;
}
