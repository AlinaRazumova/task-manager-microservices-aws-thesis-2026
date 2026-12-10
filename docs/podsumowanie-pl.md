# Podsumowanie projektu — do obrony

[← Powrót do README](../README.md)

**Temat:** Projekt i implementacja chmurowej aplikacji internetowej w architekturze mikroserwisów z wykorzystaniem AWS.

## Cel pracy

Celem było stworzenie działającego systemu do zarządzania zadaniami. Aplikacja umożliwia rejestrację, logowanie, tworzenie i przypisywanie zadań, zmianę statusu, przeglądanie powiadomień oraz historii operacji.

## Architektura

Backend składa się z trzech usług FastAPI: **Auth Service**, **Task Service** i **Notification Service**. Frontend został wykonany w React. Usługi komunikują się przez REST API, korzystają z JWT i zapisują dane w PostgreSQL. Lokalnie całość uruchamia Docker Compose.

## Bezpieczeństwo

Dostęp do funkcji zależy od roli: `user`, `manager` lub `admin`. Użytkownik standardowy ma ograniczony dostęp do zadań; administrator zarządza rolami.

## Testowanie

Przeprowadzono testy jednostkowe, smoke testy oraz testy integracyjne na osobnym środowisku testowym. W ostatnich udanych uruchomieniach lokalnych: 12 testów jednostkowych, 6 kontroli API i 3 testy integracyjne.

## AWS

W ramach projektu przetestowano Amazon ECR, ECS Fargate, RDS PostgreSQL, Application Load Balancer i CloudWatch. Zasoby chmurowe zostały później zatrzymane lub usunięte ze względu na koszty. GitHub Actions służy do automatycznego testowania kodu; nie jest to automatyczny deployment na AWS.

## Ograniczenia

System jest prototypem inżynierskim. Mikroserwisy korzystają ze wspólnej bazy PostgreSQL, a powiadomienia są wewnętrzne — nie są wysyłane jako e-mail.
