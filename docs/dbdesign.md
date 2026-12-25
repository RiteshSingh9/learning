# Untitled Diagram documentation
## Summary

- [Introduction](#introduction)
- [Database Type](#database-type)
- [Table Structure](#table-structure)
	- [firms](#firms)
	- [employees](#employees)
	- [passwords](#passwords)
	- [refresh_sessions](#refresh_sessions)
	- [tasks](#tasks)
	- [audit_logs](#audit_logs)
	- [auth_logs](#auth_logs)
	- [task_activity_logs](#task_activity_logs)
- [Relationships](#relationships)
- [Database Diagram](#database-diagram)

## Introduction

## Database type

- **Database system:** PostgreSQL
## Table structure

### firms

| Name           | Type         | Settings                 | References | Note |
| -------------- | ------------ | ------------------------ | ---------- | ---- |
| **id**         | UUID         | 🔑 PK, not null          |            |      |
| **firm_name**  | VARCHAR(255) | not null                 |            |      |
| **firm_email** | VARCHAR(255) | not null, unique         |            |      |
| **gst_no**     | VARCHAR(255) | null, unique             |            |      |
| **pan_no**     | VARCHAR(255) | null, unique             |            |      |
| **slug**       | VARCHAR(255) | null                     |            |      |
| **is_active**  | BOOLEAN      | not null, default: false |            |      |
| **created_at** | TIMESTAMPTZ  | not null                 |            |      |
| **updated_at** | TIMESTAMPTZ  | null                     |            |      | 


### employees

| Name           | Type           | Settings                 | References                 | Note |
| -------------- | -------------- | ------------------------ | -------------------------- | ---- |
| **id**         | UUID           | 🔑 PK, not null          |                            |      |
| **email**      | VARCHAR(255)   | not null, unique         |                            |      |
| **first_name** | VARCHAR(255)   | not null                 |                            |      |
| **last_name**  | VARCHAR(255)   | not null                 |                            |      |
| **is_active**  | BOOLEAN        | not null, default: false |                            |      |
| **role**       | EMPLOYEE_ROLES | not null                 |                            |      |
| **firm_id**    | UUID           | not null                 | fk_employees_firm_id_firms |      |
| **created_at** | TIMESTAMPTZ    | not null                 |                            |      |
| **updated_at** | TIMESTAMPTZ    | null                     |                            |      | 


#### Unique constraints
| Name               | Columns     |
| ------------------ | ----------- |
| employees_unique_0 | firm_id, id |
### passwords

| Name              | Type        | Settings         | References                     | Note |
| ----------------- | ----------- | ---------------- | ------------------------------ | ---- |
| **id**            | UUID        | 🔑 PK, not null  |                                |      |
| **user_id**       | UUID        | not null, unique | fk_passwords_user_id_employees |      |
| **password_hash** | TEXT        | not null         |                                |      |
| **updated_at**    | TIMESTAMPTZ | not null         |                                |      | 


### refresh_sessions

| Name              | Type        | Settings         | References                                         | Note                                                                                |
| ----------------- | ----------- | ---------------- | -------------------------------------------------- | ----------------------------------------------------------------------------------- |
| **id**            | UUID        | 🔑 PK, not null  |                                                    |                                                                                     |
| **firm_id**       | UUID        | not null         | fk_refresh_sessions_user_id_employees              |                                                                                     |
| **user_id**       | UUID        | not null         | fk_refresh_sessions_user_id_employees              |                                                                                     |
| **family_id**     | UUID        | not null         |                                                    | Groups one login chain; if a revoked token is replayed, revoke the entire family_id |
| **token_hash**    | TEXT        | not null, unique |                                                    | Unique to block duplicate hash                                                      |
| **expires_at**    | TIMESTAMPTZ | not null         |                                                    |                                                                                     |
| **revoke_at**     | TIMESTAMPTZ | null             |                                                    |                                                                                     |
| **replace_by_id** | UUID        | null             | fk_refresh_sessions_replace_by_id_refresh_sessions | id of new token who will  replace the old one                                       |
| **user_agent**    | TEXT        | null             |                                                    |                                                                                     |
| **ip_address**    | INET        | null             |                                                    |                                                                                     |
| **created_at**    | TIMESTAMPTZ | not null         |                                                    |                                                                                     | 


#### Indexes
| Name                     | Unique | Columns          |
| ------------------------ | ------ | ---------------- |
| refresh_sessions_index_0 |        | firm_id, user_id |
| refresh_sessions_index_1 |        | family_id        |
### tasks

| Name               | Type          | Settings        | References                                                                                                                | Note |
| ------------------ | ------------- | --------------- | ------------------------------------------------------------------------------------------------------------------------- | ---- |
| **id**             | UUID          | 🔑 PK, not null |                                                                                                                           |      |
| **firm_id**        | UUID          | not null        | fk_tasks_firm_id_firms, fk_tasks_created_by_id_employees, fk_tasks_assigned_to_id_employees, fk_tasks_review_by_employees |      |
| **title**          | VARCHAR(200)  | not null        |                                                                                                                           |      |
| **description**    | VARCHAR(500)  | null            |                                                                                                                           |      |
| **status**         | TASK_STATUS   | not null        |                                                                                                                           |      |
| **priority**       | TASK_PRIORITY | not null        |                                                                                                                           |      |
| **created_by_id**  | UUID          | not null        | fk_tasks_created_by_id_employees                                                                                          |      |
| **task_type**      | TASK_TYPE     | null            |                                                                                                                           |      |
| **due_date**       | TIMESTAMPTZ   | null            |                                                                                                                           |      |
| **assigned_to_id** | UUID          | null            | fk_tasks_assigned_to_id_employees                                                                                         |      |
| **submitted_at**   | TIMESTAMPTZ   | null            |                                                                                                                           |      |
| **review_by**      | UUID          | null            | fk_tasks_review_by_employees                                                                                              |      |
| **review_at**      | TIMESTAMPTZ   | null            |                                                                                                                           |      |
| **review_note**    | TEXT          | null            |                                                                                                                           |      |
| **created_at**     | TIMESTAMPTZ   | not null        |                                                                                                                           |      |
| **updated_at**     | TIMESTAMPTZ   | null            |                                                                                                                           |      | 


#### Indexes
| Name          | Unique | Columns                         |
| ------------- | ------ | ------------------------------- |
| tasks_index_0 |        | firm_id, status                 |
| tasks_index_1 |        | firm_id, assigned_to_id, status |
| tasks_index_2 |        | firm_id, due_date               |
#### Unique constraints
| Name           | Columns     |
| -------------- | ----------- |
| tasks_unique_0 | firm_id, id |
### audit_logs

| Name            | Type         | Settings        | References                                                    | Note |
| --------------- | ------------ | --------------- | ------------------------------------------------------------- | ---- |
| **id**          | UUID         | 🔑 PK, not null |                                                               |      |
| **firm_id**     | UUID         | not null        | fk_audit_logs_firm_id_firms, fk_audit_logs_actor_id_employees |      |
| **actor_id**    | UUID         | null            | fk_audit_logs_actor_id_employees                              |      |
| **action**      | VARCHAR(100) | not null        |                                                               |      |
| **entity_type** | VARCHAR(50)  | not null        |                                                               |      |
| **entity_id**   | UUID         | not null        |                                                               |      |
| **old_values**  | JSONB        | null            |                                                               |      |
| **new_values**  | JSONB        | null            |                                                               |      |
| **request_id**  | UUID         | null            |                                                               |      |
| **ip_address**  | INET         | null            |                                                               |      |
| **user_agent**  | TEXT         | null            |                                                               |      |
| **created_at**  | TIMESTAMPTZ  | not null        |                                                               |      | 


#### Indexes
| Name               | Unique | Columns                         |
| ------------------ | ------ | ------------------------------- |
| audit_logs_index_0 |        | firm_id, created_at             |
| audit_logs_index_1 |        | firm_id, entity_type, entity_id |
### auth_logs

| Name                | Type         | Settings        | References                                                     | Note |
| ------------------- | ------------ | --------------- | -------------------------------------------------------------- | ---- |
| **id**              | UUID         | 🔑 PK, not null |                                                                |      |
| **firm_id**         | UUID         | null            | fk_auth_logs_firm_id_firms, fk_auth_logs_employee_id_employees |      |
| **employee_id**     | UUID         | null            | fk_auth_logs_employee_id_employees                             |      |
| **email_attempted** | VARCHAR(255) | not null        |                                                                |      |
| **event_type**      | VARCHAR(50)  | not null        |                                                                |      |
| **success**         | BOOLEAN      | not null        |                                                                |      |
| **failure_reason**  | VARCHAR(100) | null            |                                                                |      |
| **request_id**      | UUID         | null            |                                                                |      |
| **ip_address**      | INET         | null            |                                                                |      |
| **user_agent**      | TEXT         | null            |                                                                |      |
| **created_at**      | TIMESTAMPTZ  | not null        |                                                                |      | 


#### Indexes
| Name              | Unique | Columns                     |
| ----------------- | ------ | --------------------------- |
| auth_logs_index_0 |        | email_attempted, created_at |
| auth_logs_index_1 |        | firm_id, created_at         |
### task_activity_logs

| Name            | Type        | Settings        | References                                                                                                         | Note |
| --------------- | ----------- | --------------- | ------------------------------------------------------------------------------------------------------------------ | ---- |
| **id**          | UUID        | 🔑 PK, not null |                                                                                                                    |      |
| **firm_id**     | UUID        | not null        | fk_task_activity_logs_firm_id_firms, fk_task_activity_logs_task_id_tasks, fk_task_activity_logs_actor_id_employees |      |
| **task_id**     | UUID        | not null        | fk_task_activity_logs_task_id_tasks                                                                                |      |
| **actor_id**    | UUID        | null            | fk_task_activity_logs_actor_id_employees                                                                           |      |
| **action**      | VARCHAR(50) | not null        |                                                                                                                    |      |
| **from_status** | TASK_STATUS | null            |                                                                                                                    |      |
| **to_status**   | TASK_STATUS | null            |                                                                                                                    |      |
| **note**        | TEXT        | null            |                                                                                                                    |      |
| **created_at**  | TIMESTAMPTZ | not null        |                                                                                                                    |      | 


#### Indexes
| Name                       | Unique | Columns                      |
| -------------------------- | ------ | ---------------------------- |
| task_activity_logs_index_0 |        | firm_id, task_id, created_at |
## Relationships

- **passwords to employees**: one_to_one
- **employees to firms**: many_to_one
- **tasks to firms**: many_to_one
- **tasks to employees**: many_to_one
- **tasks to employees**: many_to_one
- **tasks to employees**: many_to_one
- **audit_logs to firms**: many_to_one
- **audit_logs to employees**: many_to_one
- **auth_logs to firms**: many_to_one
- **auth_logs to employees**: many_to_one
- **task_activity_logs to firms**: many_to_one
- **task_activity_logs to tasks**: many_to_one
- **task_activity_logs to employees**: many_to_one
- **refresh_sessions to employees**: many_to_one
- **refresh_sessions to refresh_sessions**: many_to_one

## Database Diagram

```mermaid
erDiagram
	passwords ||--|| employees : references
	employees }o--|| firms : references
	tasks }o--|| firms : references
	tasks }o--|| employees : references
	tasks }o--|| employees : references
	tasks }o--|| employees : references
	audit_logs }o--|| firms : references
	audit_logs }o--|| employees : references
	auth_logs }o--|| firms : references
	auth_logs }o--|| employees : references
	task_activity_logs }o--|| firms : references
	task_activity_logs }o--|| tasks : references
	task_activity_logs }o--|| employees : references
	refresh_sessions }o--|| employees : references
	refresh_sessions }o--|| refresh_sessions : references

	firms {
		UUID id
		VARCHAR(255) firm_name
		VARCHAR(255) firm_email
		VARCHAR(255) gst_no
		VARCHAR(255) pan_no
		VARCHAR(255) slug
		BOOLEAN is_active
		TIMESTAMPTZ created_at
		TIMESTAMPTZ updated_at
	}

	employees {
		UUID id
		VARCHAR(255) email
		VARCHAR(255) first_name
		VARCHAR(255) last_name
		BOOLEAN is_active
		EMPLOYEE_ROLES role
		UUID firm_id
		TIMESTAMPTZ created_at
		TIMESTAMPTZ updated_at
	}

	passwords {
		UUID id
		UUID user_id
		TEXT password_hash
		TIMESTAMPTZ updated_at
	}

	refresh_sessions {
		UUID id
		UUID firm_id
		UUID user_id
		UUID family_id
		TEXT token_hash
		TIMESTAMPTZ expires_at
		TIMESTAMPTZ revoke_at
		UUID replace_by_id
		TEXT user_agent
		INET ip_address
		TIMESTAMPTZ created_at
	}

	tasks {
		UUID id
		UUID firm_id
		VARCHAR(200) title
		VARCHAR(500) description
		TASK_STATUS status
		TASK_PRIORITY priority
		UUID created_by_id
		TASK_TYPE task_type
		TIMESTAMPTZ due_date
		UUID assigned_to_id
		TIMESTAMPTZ submitted_at
		UUID review_by
		TIMESTAMPTZ review_at
		TEXT review_note
		TIMESTAMPTZ created_at
		TIMESTAMPTZ updated_at
	}

	audit_logs {
		UUID id
		UUID firm_id
		UUID actor_id
		VARCHAR(100) action
		VARCHAR(50) entity_type
		UUID entity_id
		JSONB old_values
		JSONB new_values
		UUID request_id
		INET ip_address
		TEXT user_agent
		TIMESTAMPTZ created_at
	}

	auth_logs {
		UUID id
		UUID firm_id
		UUID employee_id
		VARCHAR(255) email_attempted
		VARCHAR(50) event_type
		BOOLEAN success
		VARCHAR(100) failure_reason
		UUID request_id
		INET ip_address
		TEXT user_agent
		TIMESTAMPTZ created_at
	}

	task_activity_logs {
		UUID id
		UUID firm_id
		UUID task_id
		UUID actor_id
		VARCHAR(50) action
		TASK_STATUS from_status
		TASK_STATUS to_status
		TEXT note
		TIMESTAMPTZ created_at
	}
```