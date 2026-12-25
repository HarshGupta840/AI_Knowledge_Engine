# TechNova — System Architecture

## 1. Architecture Overview

TechNova uses a microservices-based architecture.

The platform consists of multiple independently managed
services that communicate through internal APIs and
service integrations.

Each service is responsible for a specific business capability.

The architecture is designed to separate business responsibilities
while allowing services to collaborate to complete customer workflows.

## 2. Core Services

The platform currently contains five core services.

### Payment Service

Service ID: SVC-001

Owner: Payments Team

Responsibility: Processes customer payments and returns
transaction results to dependent services.

Criticality: CRITICAL

### Authentication Service

Service ID: SVC-002

Owner: Platform Team

Responsibility: Authenticates users and validates
authentication tokens.

Criticality: CRITICAL

### Notification Service

Service ID: SVC-003

Owner: Communications Team

Responsibility: Delivers transactional and operational
notifications to customers.

Criticality: MEDIUM

### Order Management Service

Service ID: SVC-004

Owner: Commerce Team

Responsibility: Coordinates customer order processing
and communicates with payment and inventory services.

Criticality: HIGH

### Inventory Service

Service ID: SVC-005

Owner: Supply Chain Team

Responsibility: Maintains product stock information
and provides inventory availability data.

Criticality: HIGH

## 3. Service Ownership

Every core service has a designated owning team.

| Service                  | Owning Team         |
| ------------------------ | ------------------- |
| Payment Service          | Payments Team       |
| Authentication Service   | Platform Team       |
| Notification Service     | Communications Team |
| Order Management Service | Commerce Team       |
| Inventory Service        | Supply Chain Team   |

The owning team is responsible for service reliability,
maintenance, monitoring, and incident investigation.

## 4. Service Dependencies

The platform has the following direct service dependencies.

### Order Management Service → Payment Service

The Order Management Service depends on the Payment Service
to process customer transactions during order placement.

A payment failure can interrupt order completion.

### Order Management Service → Inventory Service

The Order Management Service depends on the Inventory Service
to check product availability.

Incorrect inventory information can affect order fulfillment.

### Payment Service → Authentication Service

The Payment Service depends on the Authentication Service
for authentication token validation.

Authentication failures can result in rejected payment requests.

### Payment Service → Notification Service

The Payment Service communicates with the Notification Service
to trigger payment-related customer notifications.

Notification failures can delay customer communication
without necessarily preventing payment processing.

## 5. Dependency Direction

The dependency direction represents which service requires
another service to complete its operation.

The dependency relationships are:

- Order Management Service depends on Payment Service.
- Order Management Service depends on Inventory Service.
- Payment Service depends on Authentication Service.
- Payment Service depends on Notification Service.

A dependency does not automatically mean that both services
are owned by the same team.

## 6. Business Workflow

A typical customer order involves several services.

1. The customer submits an order.
2. The Order Management Service receives the request.
3. The Inventory Service provides product availability.
4. The Payment Service processes the transaction.
5. The Authentication Service validates payment-related credentials.
6. The Payment Service returns the transaction result.
7. The Order Management Service updates the order status.
8. The Notification Service sends relevant customer updates.

The workflow depends on the availability and reliability
of multiple services.

## 7. Potential Failure Propagation

A failure in one service may affect services that depend on it.

### Authentication Service Failure

If the Authentication Service cannot validate tokens:

- Payment requests may be rejected.
- The Payment Service may fail to complete transactions.
- The Order Management Service may be unable to complete
  orders that require successful payment.

### Payment Service Failure

If the Payment Service becomes unavailable:

- Order Management Service may be unable to complete payments.
- Customer orders may remain pending.
- Payment-related notifications may not be triggered.

### Inventory Service Failure

If the Inventory Service becomes unavailable:

- Order Management Service may be unable to verify stock.
- Order processing may be delayed or interrupted.

### Notification Service Failure

If the Notification Service becomes unavailable:

- Payment confirmation notifications may be delayed.
- Order status notifications may not reach customers.

## 8. Incident Investigation and Ownership

When an incident affects multiple services, investigation
should consider both the directly affected service and
its dependency relationships.

The responsible teams should coordinate as follows:

| Service                  | Responsible Team    |
| ------------------------ | ------------------- |
| Payment Service          | Payments Team       |
| Authentication Service   | Platform Team       |
| Notification Service     | Communications Team |
| Order Management Service | Commerce Team       |
| Inventory Service        | Supply Chain Team   |

The team owning the affected service should lead
the investigation and coordinate with dependent-service owners.

## 9. Architecture Documentation Purpose

This document describes the service topology,
ownership relationships, dependency direction,
and potential failure propagation paths.

It should be used alongside individual service documents,
incident postmortems, and operational runbooks
when investigating cross-service problems.
