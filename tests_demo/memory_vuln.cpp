#include <iostream>
#include <vector>

void traiter_donnees(const std::vector<int>& data) {
    // Faille : Allocation dynamique jamais libérée (Memory Leak)
    int* tableau = new int[100];
    tableau[0] = 42;

    // Problème d'optimisation : double boucle inutile O(n^2)
    for (size_t i = 0; i < data.size(); i++) {
        for (size_t j = 0; j < data.size(); j++) {
            if (i != j && data[i] == data[j]) {
                std::cout << "Doublon trouve\n";
            }
        }
    }
}
