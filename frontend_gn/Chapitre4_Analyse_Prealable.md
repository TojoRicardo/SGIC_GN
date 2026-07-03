# Chapitre 4. Analyse préalable

Il est essentiel de réaliser une analyse préalable afin d'évaluer l'existant, d'en identifier les points forts et les faiblesses de l'organisation actuelle, de formuler une critique constructive, et ainsi de proposer des solutions enfin la comparaison de outils utilisé de la réalisation.

## 4.1. Analyse de l'existant

Pour garantir que ce projet réponde aux attentes des utilisateurs et assure une fiabilité optimale, il est essentiel de commencer par examiner le système actuel. Cette analyse permet de proposer une solution innovante ou d'identifier des améliorations pour moderniser le fonctionnement de gestion criminelle de la Gendarmerie Nationale. L'état actuel peut être illustré de différentes manières, notamment par un diagramme spatio-temporel ou un diagramme de flux.

### 4.1.1. Organisation actuelle (traitement actuel et personnel impliqué)

Avant la mise en place du système de gestion criminelle (SGIC), la gestion des informations criminelles au sein de la Gendarmerie Nationale se faisait principalement de manière manuelle et décentralisée. Les fiches criminelles étaient généralement enregistrées sur des supports papier, avec des fichiers physiques conservés dans des dossiers. Les informations concernant les suspects, les infractions, et les preuves étaient documentées manuellement, ce qui rendait difficile la recherche et le partage d'informations entre les différents services.

Les opérations de biométrie, incluant les empreintes digitales et les photos d'identification, étaient souvent stockées dans des formats physiques ou dans des fichiers numériques non centralisés, limitant la capacité de recherche rapide et de croisement des données. La génération de rapports et de statistiques nécessitait un traitement manuel long et sujet aux erreurs.

Aujourd'hui, avec l'évolution du monde technologique et les besoins croissants en matière de sécurité et de gestion efficace des informations criminelles, il devient essentiel de développer cette plateforme numérique pour permettre aux responsables et aux enquêteurs de suivre, gérer et analyser les données criminelles de manière centralisée, sécurisée et efficace.

Le personnel impliqué comprend principalement :
- Les Administrateurs Système : responsables de la gestion globale du système, des utilisateurs et des permissions
- Les Enquêteurs Principaux : en charge de la création et gestion des fiches criminelles, des enquêtes et des preuves
- Les Analystes : responsables de la génération de rapports, d'analyses statistiques et d'analyses prédictives
- Les Observateurs Externes : ayant un accès en lecture seule pour la consultation des données

### 4.1.2. Inventaire des moyens matériels et logiciels

Il s'agit d'une approche méthodique visant à optimiser la gestion des ressources, à garantir leur sécurité et à planifier efficacement leur maintenance.

Ce tableau présente les matériels utilisés à la réalisation de ce projet.

**Tableau 6 : Moyens matériels**

| NOM DU MATERIEL | CARACTERISTIQUE | NOMBRE |
|----------------|-----------------|--------|
| Ordinateur Portable | Processeur: Intel Core i7, RAM : 12Go, Stockage : 1To, 240 SSD | 1 |
| Imprimante | L'imprimante/scanner LWD7500<br>Type : Imprimante multifonction (impression, numérisation, copie).<br>Technologie d'impression : Jet d'encre ou laser, avec une vitesse allant jusqu'à 40 pages par minute.<br>Connectivité : USB 2.0, Wi-Fi, Ethernet, Bluetooth. | 1 |
| Switch | Type : Switch réseau non administrable, administrable,<br>Ports : Nombre de ports Ethernet (souvent 5, 8, 16, 24 ou plus),<br>Vitesse de connexion : Ports de 10/100/1000 Mbps (Gigabit Ethernet) ou 1 Gbps et 10 Gbps dans les modèles plus avancés,<br>Connectivité : Ports RJ-45 pour Ethernet, parfois avec des ports SFP (pour la fibre optique) dans les modèles administrables,<br>Fonctionnement : Mode de commutation de couche 2 (Ethernet) ou de couche 3 (avec routage dans les modèles plus avancés). | 1 |

On présente dans ce tableau suivant les logiciels qu'on a utilisés dans ce projet.

**Tableau 7 : Moyens logiciels**

| NOM LOGICIEL | VERSION | UTILITE |
|--------------|---------|---------|
| Visual Studio Code | 1.95+ | Un éditeur de code léger et polyvalent qui prend en charge plusieurs langages de programmation, notamment JavaScript, JSX, et offre des extensions puissantes pour le développement React. |
| Node.js | >=18.0.0 | Environnement d'exécution JavaScript qui permet d'exécuter JavaScript côté serveur et de gérer les dépendances du projet via npm. |
| npm | >=9.0.0 | Gestionnaire de paquets pour Node.js, utilisé pour installer et gérer les dépendances du projet. |
| Git | - | Système de contrôle de version distribué permettant de suivre les modifications du code source et de collaborer efficacement. |
| Vite | 6.0.1 | Outil de build moderne et rapide pour applications web, utilisé comme bundler pour le développement et la production de l'application React. |
| React Developer Tools | - | Extension de navigateur permettant d'inspecter et de déboguer les composants React dans l'application. |
| Brave | 1.71.118+ | Un navigateur web rapide et sécurisé qui bloque les publicités et les trackers par défaut, offrant une navigation privée et une meilleure protection des données personnelles tout en optimisant la vitesse de chargement des pages. Utilisé pour tester l'application. |
| PostCSS | 8.5.6 | Outil de transformation CSS qui permet d'utiliser des fonctionnalités CSS modernes et de les transformer en CSS compatible avec les navigateurs. |
| ESLint | 9.15.0 | Outil d'analyse statique du code JavaScript/JSX pour détecter les erreurs et faire respecter les conventions de codage. |
| Prettier | 3.3.3 | Formateur de code automatique pour maintenir un style de code cohérent dans tout le projet. |
| Stylelint | 16.25.0 | Linter CSS qui permet de maintenir la cohérence du code CSS et de détecter les erreurs de style. |

## 4.2. Critique de l'existant (points forts et points faibles)

Suite à l'analyse des organisations existantes, nous identifierons et décrirons les forces et faiblesses de ce système actuel.

**Tableau 8 : Points forts et points faibles de l'actuel**

| POINTS FORTS | POINTS FAIBLES |
|--------------|----------------|
| • Simplicité du processus : Les opérations manuelles sont souvent faciles à comprendre et ne nécessitent pas de formation technique poussée. | • Temps et efficacité limités : Le traitement et la gestion des dossiers criminels manuels sont lents et peu adaptés aux volumes importants de données. La recherche d'informations nécessite un temps considérable. |
| • Faibles coûts initiaux : Le système manuel ne requiert pas de logiciels spécialisés, de matériel informatique avancé, ni de compétences en informatique, ce qui limite les coûts de démarrage. | • Sécurité et confidentialité limitées : Les registres physiques sont exposés aux risques de vol, de manipulation non autorisée, de perte ou de détérioration. Il n'existe pas de traçabilité des accès aux informations. |
| • Indépendance de la technologie : Le système manuel fonctionne sans dépendre d'infrastructures technologiques qui pourraient tomber en panne. | • Difficulté de partage et de collaboration : Le partage d'informations entre différents services et unités de la gendarmerie est compliqué et lent. La collaboration sur les dossiers est limitée. |
| • Pas de problèmes de compatibilité : Aucun souci de compatibilité de formats ou de versions de logiciels. | • Limites de stockage : L'accumulation de dossiers papier occupe beaucoup d'espace physique et rend difficile la gestion à long terme. |
| | • Absence de recherche avancée : Il est difficile de faire des recherches croisées, des analyses statistiques ou des corrélations entre différents dossiers. |
| | • Pas de sauvegarde automatique : Les risques de perte de données en cas de sinistre (incendie, inondation) sont élevés. |
| | • Pas d'audit trail : Aucune traçabilité des modifications, consultations ou actions effectuées sur les dossiers. |
| | • Pas d'intégration avec les technologies modernes : Impossible d'intégrer la biométrie numérique avancée, la reconnaissance faciale, ou les analyses prédictives. |

## 4.3. Conception avant projet

La phase de conception avant-projet est cruciale pour définir les solutions du projet, en analysant les outils et les méthodes utilisé pour la réalisation effective du projet.

### 4.3.1. Proposition des solutions

Pour pallier ces insuffisances, nous proposerons plusieurs solutions afin de remédier aux points faibles identifiés.

• **Solution 1** : Acheter une plateforme web déjà existante

• **Solution 2** : Développer une application web qui répond au besoin des clients.

• **Solution 3** : Utilisation d'un logiciel gratuit/open-source pour le développement de ce système dans l'internet.

Le tableau 9 présente une analyse comparative des différentes solutions suggérées.

**Tableau 9 : Tableau comparatif des solutions**

| SOLUTIONS | AVANTAGES | INCONVENIENTS |
|-----------|-----------|---------------|
| **Solution 1** | • Les plateformes déjà existantes sont prêtes à l'emploi, ce qui réduit considérablement le temps de développement.<br>• Elles incluent généralement des modules robustes et testés pour la gestion criminelle, souvent adaptés aux besoins des forces de l'ordre.<br>• Support technique et maintenance généralement inclus. | • Coût initial et frais récurrents élevés (licences, maintenance, support)<br>• Personnalisation limitée selon les besoins spécifiques de la Gendarmerie Nationale<br>• Les plateformes packagées peuvent inclure des fonctionnalités qui ne seront pas utilisées ou manquer de fonctionnalités spécifiques nécessaires<br>• Dépendance vis-à-vis du fournisseur pour les évolutions futures<br>• Adaptation aux réglementations locales (Madagascar) peut être complexe |
| **Solution 2** | • L'application est conçue sur mesure pour répondre exactement aux exigences de la Gendarmerie Nationale<br>• Le développement en interne permet une adaptation rapide aux changements de besoins et une grande flexibilité pour ajouter de nouvelles fonctionnalités au fil du temps<br>• Contrôle total sur la sécurité, les données et l'infrastructure<br>• Possibilité d'intégrer des technologies spécifiques (reconnaissance faciale, biométrie avancée)<br>• Conformité totale avec les réglementations locales et les procédures internes | • Temps et coût de développement élevés<br>• Nécessite une équipe de développement compétente<br>• Risques de dépassement de budget et de délais<br>• Maintenance et évolution à prévoir à long terme |
| **Solution 3** | • Coût réduit voire gratuit pour les solutions open-source<br>• Les logiciels gratuits, notamment open source, permettent souvent une personnalisation et une flexibilité considérables pour adapter le système aux besoins spécifiques de l'organisation<br>• Support communautaire généralement disponible<br>• Pas de dépendance vis-à-vis d'un fournisseur unique | • Fonctionnalités limitées : Les logiciels gratuits peuvent offrir des fonctionnalités de base uniquement, nécessitant parfois un investissement pour des fonctionnalités avancées ou un module premium<br>• Sécurité et fiabilité : Certains logiciels gratuits manquent de garanties de sécurité, ce qui peut exposer le système aux risques de cyberattaques ou de perte de données<br>• Documentation parfois incomplète ou en langue étrangère<br>• Support technique limité comparé aux solutions commerciales<br>• Intégration avec les systèmes existants peut être complexe |

**Choix de la solution :**

Nous avons opté pour la deuxième solution, car développer une application sur mesure est bien plus adapté et fiable pour répondre aux besoins spécifiques de la Gendarmerie Nationale. Cette approche permet une personnalisation complète, un contrôle total sur la sécurité des données sensibles, et une intégration optimale avec les processus opérationnels existants.

### 4.3.2. Méthodes de conception et outils utilisés (Choix, Justification et présentation)

La création de programmes informatiques, même les plus simples, exige toujours une certaine réflexion de la part des développeurs. Dans notre cas, la réalisation du projet demande une réflexion approfondie, d'où l'importance d'utiliser des méthodes de conception. Il est donc essentiel de les définir et de les présenter ici avant de démarrer le développement de notre système.

#### a. Choix de méthode de conception

La conception constitue une phase essentielle pour garantir le succès de projet. Indépendamment de l'architecture applicative choisie, la conception du système nécessite l'utilisation d'une technique de modélisation des données adaptée aux besoins décisionnels. Ce modèle joue un rôle de support d'échange entre les clients et les développeurs, tout en servant de base pour la conception, le développement, la maintenance et les évolutions futures du système.

Pour déterminer la méthode de conception la plus appropriée, nous avons comparé les avantages et les inconvénients des approches 2TUP et MERISE, on se présente dans un tableau la comparaison de ces méthodes.

**Tableau 10 : Comparatif des méthodes de conception**

| Méthodes | Avantages | Inconvénients |
|----------|-----------|---------------|
| **2TUP** | • Approche itérative et incrémentale<br>• Séparation claire des couches<br>• Favorise la réutilisation de composants<br>• Facilité d'adaptation aux changements de besoins<br>• Adapté aux architectures modernes (client-serveur, microservices) | • Moins documentée et standardisée que d'autres méthodes<br>• Peut nécessiter des ajustements fréquents pendant le développement<br>• Peut être difficile à maîtriser pour les nouveaux développeurs<br>• Moins de visibilité sur la structure globale au début du projet |
| **MERISE** | • Méthode structurée et bien documentée<br>• Favorise une bonne communication entre les parties prenantes<br>• Offre des outils de modélisation visuels<br>• Permet une approche globale de la gestion de projet<br>• Très adaptée aux systèmes transactionnels avec bases de données relationnelles | • Peut être rigide et complexe pour de petits projets<br>• Nécessite un investissement en temps pour la modélisation<br>• Peut ne pas être adaptée aux systèmes orientés objet modernes<br>• Les concepts peuvent être difficiles à comprendre pour les débutants<br>• Moins flexible pour les projets nécessitant une évolution rapide |

**Choix de la méthode :**

Après avoir examiné ces deux méthodes de conception, nous avons conclu que la méthode 2TUP (approche itérative) est la plus appropriée pour ce projet en raison de ses nombreux avantages, notamment sa flexibilité et son adaptation aux architectures modernes web comme React avec API REST. Cette approche permet une évolution progressive du système en s'adaptant aux retours des utilisateurs.

#### b. Choix d'outils de modélisation

Un outil de modélisation permet de représenter un système technique à l'aide d'un ordinateur. Utiliser un tel outil est plus efficace que de réaliser la modélisation manuellement, car cela permet d'économiser du temps. Pour notre modélisation avec UML et les diagrammes de flux, nous avons opté pour des outils de documentation textuelle et de diagrammes en ligne, car ce sont les outils qui s'alignent le mieux avec nos exigences de modélisation et la nature web du projet. Ces outils permettent de créer des diagrammes UML (diagrammes de classe, de séquence, de cas d'usage, etc.) et des diagrammes de flux de données nécessaires à la conception du système de gestion criminelle.

#### c. Choix du langage de programmation

Le choix se fait entre Python (Django) et Node.js (JavaScript), ils sont des technologies populaires pour le développement d'applications web, chacune ayant ses propres caractéristiques. Bien qu'ils appartiennent à la même catégorie d'applications web, leurs caractéristiques et leurs paradigmes de développement diffèrent considérablement.

**Node.js** est un environnement d'exécution JavaScript construit sur le moteur V8 de Google Chrome, permettant aux développeurs de créer des applications web évolutives et performantes côté serveur. Lancé en 2009 par Ryan Dahl, il est apprécié pour sa capacité à gérer des applications en temps réel grâce à son architecture non-bloquante et à son modèle événementiel.

**Python** avec Django, créé par Guido van Rossum et le framework Django développé par Adrian Holovaty et Simon Willison en 2005, est un langage de programmation de haut niveau, connu pour sa simplicité et sa lisibilité. Utilisé dans divers domaines comme le développement web, la science des données et l'intelligence artificielle, Django facilite le développement d'applications robustes et modulaires avec une architecture MVC intégrée.

D'abord, on récapitule sous forme d'un tableau la différence de ces deux langages de programmations.

**Tableau 11 : Comparaison des langages de programmation**

| CRITERE | PYTHON (Django) | JAVASCRIPT (Node.js) |
|---------|----------------|----------------------|
| **Langage** | Langage de programmation interprété avec framework Django | Environnement d'exécution JavaScript |
| **Performance** | Performance moyenne pour les applications très chargées en I/O, mais excellente pour les calculs et l'IA | Très performant pour les applications en temps réel grâce à son architecture non-bloquante |
| **Syntaxe** | Syntaxe simple et lisible, facile à apprendre | Syntaxe JavaScript, peut-être moins intuitive pour certains développeurs |
| **Écosystème** | Large écosystème avec de nombreux frameworks (Django, Flask, FastAPI, etc.) et bibliothèques pour l'IA | Écosystème riche avec des frameworks comme Express, NestJS, etc. |
| **Utilisation** | Idéal pour le développement web backend, l'analyse de données, l'IA, les systèmes complexes | Parfait pour le développement web full-stack (même langage frontend/backend), applications en temps réel |
| **Gestion des paquets** | Utilise pip pour la gestion des bibliothèques | Utilise npm pour la gestion des modules |
| **Communauté** | Grande communauté avec de nombreuses ressources, particulièrement forte en IA et data science | Communauté active et en forte croissance, très présente dans le développement web moderne |
| **Développement asynchrone** | Support avec asyncio, mais traditionnellement orienté synchrone | Orienté vers l'asynchrone, facilite le développement de fonctionnalités non-bloquantes |
| **Déploiement** | Peut nécessiter un serveur WSGI pour le déploiement (Gunicorn, uWSGI) | Facile à déployer sur des serveurs HTTP standards |
| **Framework Backend** | Django offre un ORM puissant, système d'administration intégré, sécurité intégrée | Express.js est léger et flexible, nécessite plus de configuration manuelle |

**Choix du langage backend :**

En considérant les distinctions entre les deux technologies, nous avons opté pour **Python avec Django** pour le backend en raison de :
- Sa robustesse pour les applications métier complexes nécessitant une gestion de données structurée
- Son ORM (Object-Relational Mapping) puissant qui facilite la gestion de la base de données
- Sa sécurité intégrée (CSRF, XSS protection, etc.) essentielle pour une application de gestion criminelle
- Sa compatibilité avec les bibliothèques d'intelligence artificielle et de traitement d'images nécessaires pour la reconnaissance faciale et l'analyse biométrique
- Son système d'administration Django qui permet une gestion rapide des données en développement

#### d. Choix des Framework

##### Du côté Backend

Pour la partie backend de notre projet, nous avons choisi d'utiliser **Django** (Python) car c'est un framework web haut niveau qui facilite le développement d'applications web complexes et d'API REST. Il offre des fonctionnalités clés comme la gestion automatique des routes, un système de middleware pour le traitement des requêtes, un ORM puissant pour la gestion de la base de données, et un système d'authentification et de permissions intégré. Son architecture MVC (Model-View-Controller) permet de créer des applications performantes, sécurisées et personnalisables, faisant de Django un choix idéal pour des projets nécessitant une gestion de données robuste, une sécurité élevée et une scalabilité.

##### Du côté Frontend

Plusieurs technologies permettent de développer des applications web, mais il est essentiel de sélectionner celle qui convient le mieux au projet envisagé. Le tableau ci-dessous présente les avantages et inconvénients de chaque Framework de frontend pour nous aider à identifier la solution la plus adaptée aux besoins du développement.

**Tableau 12 : Comparatif des Framework frontend**

| | AngularJS | ReactJS | VueJS |
|------------|-----------|---------|-------|
| **Performance** | Moyen | Haute | Haute |
| **Apprentissage** | Dur | Moyen | Facile |
| **Popularité** | Moyen | Plus populaire | Plus populaire |
| **Communauté des développeurs** | Grande | Très grande | Petite |
| **Extensibilité** | Haute | Haute | Faible |
| **Taille du bundle** | Grande | Modérée (avec optimisation) | Petite |
| **Flexibilité** | Moins flexible, opinionné | Très flexible, bibliothèque | Flexible, framework progressif |
| **TypeScript** | Support intégré | Support optionnel | Support optionnel |
| **Ecosystème** | Ecosystème complet mais lourd | Vaste écosystème de bibliothèques | Ecosystème modéré |

**Choix du Framework frontend :**

Après avoir comparé plusieurs frameworks, nous avons choisi **React** pour le développement du frontend, car il offre une flexibilité et des performances adaptées à notre projet. React dispose d'une documentation complète et bénéficie d'une large communauté de développeurs, facilitant ainsi la résolution de problèmes et l'intégration de nouvelles fonctionnalités. De plus, sa structure modulaire et son approche basée sur les composants permettent de créer des interfaces utilisateur dynamiques et réutilisables tout en réduisant le temps de développement. Grâce à React, il est également plus simple de détecter et de corriger des erreurs, ce qui améliore la fiabilité de l'application tout en optimisant la maintenance du code.

Les technologies frontend utilisées incluent :
- **React 18.3.1** : Bibliothèque JavaScript pour la construction d'interfaces utilisateur
- **Vite 6.0.1** : Outil de build moderne et rapide pour le développement et la production
- **React Router DOM 6.28.0** : Bibliothèque de routage pour les applications React à page unique (SPA)
- **Axios 1.7.7** : Client HTTP pour effectuer des requêtes API
- **Tailwind CSS 3.4.18** : Framework CSS utility-first pour le style rapide et cohérent
- **Recharts 2.13.3** : Bibliothèque de graphiques React pour les statistiques et rapports
- **jsPDF 3.0.4** : Bibliothèque pour la génération de documents PDF
- **Framer Motion 11.5.5** : Bibliothèque d'animation pour React

#### e. Système d'exploitation

Tout ordinateur nécessite au minimum un système d'exploitation pour servir de base aux logiciels. Nous avons à disposition Linux et Windows.

**Tableau 13 : Caractéristiques système exploitation**

| CRITERE | WINDOWS | UNIX/LINUX |
|---------|---------|------------|
| **Prix** | La majorité des versions de Windows sont payantes avec une période d'essai, mais Windows Famille est gratuit et suffisant pour les besoins de notre projet. | La majorité des distributions Linux sont disponibles gratuitement. |
| **Usage** | Idéal pour une utilisation personnelle, professionnelle, bureautique, et pour le développement d'applications web avec des outils modernes. | Privilégié pour les serveurs, le développement web avancé, la cybersécurité, l'informatique scientifique, et les environnements d'entreprise où la sécurité et la flexibilité sont essentielles. |
| **Matériel** | Les fabricants de matériel offrent généralement des pilotes spécifiques pour Windows, assurant ainsi une compatibilité optimale avec la plupart des périphériques. | Bien que compatible avec de nombreux matériels, certains périphériques peuvent nécessiter des pilotes spécifiques qui ne sont pas toujours fournis par les fabricants, ce qui peut compliquer la configuration. |
| **Outils de développement** | Excellente compatibilité avec Visual Studio Code, Node.js, et tous les outils modernes de développement web. Support natif de la plupart des outils. | Compatibilité excellente également, mais peut nécessiter quelques configurations supplémentaires pour certains outils. |
| **Facilité d'utilisation** | Interface graphique intuitive et familière pour la plupart des utilisateurs. | Peut nécessiter une période d'adaptation pour les utilisateurs non familiers avec les systèmes Unix. |

**Choix du système d'exploitation :**

On a choisi **Windows 11** comme système d'exploitation car tout d'abord, le système Windows, contrairement à Linux, est beaucoup plus connu du grand public, ce qui le rend plus facile à utiliser, et il est préinstallé sur la plupart des ordinateurs. De plus, il offre une excellente compatibilité avec tous les outils de développement modernes nécessaires au projet (Visual Studio Code, Node.js, npm, Git, etc.).

#### f. SGBD (Système de Gestion de Base de Données)

Un SGBD (Système de Gestion de Base de Données) est un logiciel qui permet de créer, gérer, manipuler et organiser des bases de données de manière structurée. Il assure la gestion des données stockées, les rendant accessibles et modifiables par plusieurs utilisateurs ou applications tout en garantissant la sécurité et la cohérence des informations.

Voici un tableau de comparaison entre le SGBD relationnel et non relationnel.

**Tableau 14 : Comparaison entre SGBD**

| TYPE DE SGBD | AVANTAGES | INCONVENIENTS |
|--------------|-----------|---------------|
| **SGBD Relationnel** | • Cohérence des données grâce aux transactions ACID<br>• Utilisation de SQL, standardisé et répandu<br>• Structure rigide, adaptée aux données structurées et critiques<br>• Garanties d'intégrité référentielle<br>• Facilite les jointures et les requêtes complexes<br>• Mature et éprouvé pour les applications métier | • Scalabilité verticale (plus coûteuse pour gérer un grand volume de données)<br>• Flexibilité limitée pour des structures de données non fixes<br>• Peut être moins performant pour certaines opérations spécifiques (ex: stockage de documents JSON volumineux) |
| **SGBD Non Relationnel** | • Scalabilité horizontale (ajout facile de serveurs pour gérer de grands volumes de données)<br>• Structure flexible, adaptée aux données non structurées ou évolutives<br>• Performances optimisées pour des opérations spécifiques (ex : clé-valeur, documents)<br>• Adapté aux applications nécessitant une vitesse d'écriture élevée | • Cohérence éventuelle (modèle BASE au lieu de ACID)<br>• Moins de standardisation dans les langages de requête<br>• Nécessite souvent une expertise en fonction du modèle (documents, colonnes, graphes, etc.)<br>• Moins adapté aux relations complexes entre données<br>• Peut compromettre l'intégrité des données dans certains cas |

**Choix du type de SGBD :**

Compte tenu de nos besoins pour une application de gestion criminelle nécessitant une cohérence absolue des données, des relations complexes entre entités (fiches criminelles, suspects, preuves, utilisateurs, etc.), et une sécurité élevée, nous avons choisi un **SGBD Relationnel**. Ce choix garantit l'intégrité référentielle, la traçabilité complète des opérations, et la cohérence des données critiques.

On présente les différents systèmes de gestion de base de données relationnels dans ce tableau.

**Tableau 15 : Comparaison entre SGBD Relationnel**

| TYPE DE SGBD RELATIONNEL | AVANTAGES | INCONVENIENTS |
|--------------------------|-----------|---------------|
| **MySQL** | • Très rapide pour des requêtes simples et des bases de données petites ou moyennes<br>• Facile à installer et à configurer<br>• Large communauté d'utilisateurs et une documentation abondante<br>• Bonne performance pour les charges modérées<br>• Intégration facile avec Django via le connecteur MySQL<br>• Open-source avec support commercial disponible<br>• Largement utilisé et éprouvé | • Moins performant pour les requêtes complexes et les jointures complexes<br>• Moins flexible pour les types de données avancés (pas de JSONB natif dans les anciennes versions)<br>• Moins extensible comparé à PostgreSQL<br>• Support limité de certaines fonctionnalités SQL avancées |
| **PostgreSQL** | • Très performant pour des requêtes complexes et des bases de données volumineuses<br>• Excellente conformité aux standards SQL<br>• Large gamme de types de données et hautement extensible avec des extensions (ex : PostGIS pour la géolocalisation)<br>• Très robuste pour la gestion des transactions avec ACID<br>• Support natif de JSON/JSONB pour les données semi-structurées<br>• Open-source avec une communauté très active | • Courbe d'apprentissage plus raide pour la configuration et l'administration<br>• Moins performant pour les petites applications ou les requêtes simples<br>• Complexité accrue pour gérer des types de données avancés comme JSONB et géospatiaux<br>• Consommation mémoire généralement plus élevée |

**Choix du SGBD :**

On utilise **MySQL** car il offre :
- Divers programmes clients permettant un accès efficace au serveur
- Une intégration native et excellente avec Django via le connecteur MySQL
- Une facilité d'administration et de maintenance
- Une performance suffisante pour les besoins de l'application
- Une large communauté et une documentation abondante facilitant la résolution des problèmes
- Le SGBD demandé par l'organisation pour la standardisation des infrastructures

---

*Document généré pour le projet Système de Gestion Criminelle (SGIC) - Gendarmerie Nationale*

