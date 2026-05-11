````md
# Op_Research_Projet_Ennouni_Mourtada

## Description

Projet de Recherche Opérationnelle portant sur :

- Ford-Fulkerson / Edmonds-Karp
- Flot maximum
- Min cut
- Min Cost Flow
- Détection de cycles négatifs

Aucune bibliothèque spécialisée de graphes/flots (comme NetworkX) n’a été utilisée.

---

## Structure du projet

```bash
.
├── graph.py
├── max_flow.py
├── min_cost_flow.py
├── negative_cycle.py
├── utils.py
├── tests.py
├── main.py
└── README.md
````

---

## Algorithmes implémentés

### 1. Ford-Fulkerson / Edmonds-Karp

* recherche de chemins augmentants avec BFS
* calcul du flot maximum
* calcul de min cut

---

### 2. Min Cost Flow

Deux versions :

* Bellman-Ford
* Dijkstra avec potentiels

---

### 3. Détection de cycles négatifs

Implémentée avec Bellman-Ford.

---

## Graphe résiduel

Le projet utilise une structure de graphe résiduel avec :

* arcs directs
* arcs inverses
* capacités résiduelles

Chaque arête contient :

* destination
* capacité
* coût
* flot
* référence vers l’arête inverse

---

## Exécution

Lancer :

```bash
python main.py
```

ou :

```bash
python tests.py
```

---

## Auteur

Mourtada Essadik Ennouni

```
```
