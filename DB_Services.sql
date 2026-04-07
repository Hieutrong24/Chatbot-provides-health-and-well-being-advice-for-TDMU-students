CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE SCHEMA IF NOT EXISTS chat;
CREATE SCHEMA IF NOT EXISTS knowledge;
CREATE SCHEMA IF NOT EXISTS user_mood;
CREATE SCHEMA IF NOT EXISTS risk;

CREATE TABLE chat.chat_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_user_id UUID NOT NULL,
    consent_version VARCHAR(30) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'active',
    channel VARCHAR(20) NOT NULL DEFAULT 'web',
    locale VARCHAR(10) NOT NULL DEFAULT 'vi-VN',
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    last_message_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    ended_at TIMESTAMPTZ NULL,
    end_reason VARCHAR(30) NULL,
    risk_level_snapshot VARCHAR(20) NOT NULL DEFAULT 'none',
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    deleted_at TIMESTAMPTZ NULL,
    CHECK (status IN ('active','closed','emergency_stopped','withdrawn','deleted')),
    CHECK (channel IN ('web','app')),
    CHECK (risk_level_snapshot IN ('none','low','medium','high','critical')),
    CHECK (ended_at IS NULL OR ended_at >= started_at),
    CHECK (end_reason IS NULL OR end_reason IN ('user_closed','timeout','consent_revoked','risk_escalated','system_error')),
    CHECK (deleted_at IS NULL OR deleted_at >= created_at)
);

CREATE INDEX idx_chat_sessions_user_created_at
    ON chat.chat_sessions (anonymous_user_id, created_at DESC);

CREATE INDEX idx_chat_sessions_status_created_at
    ON chat.chat_sessions (status, created_at DESC);

CREATE INDEX idx_chat_sessions_last_message_at
    ON chat.chat_sessions (last_message_at DESC);

CREATE TABLE chat.chat_messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID NOT NULL REFERENCES chat.chat_sessions(id) ON DELETE CASCADE,
    message_seq INTEGER NOT NULL,
    role VARCHAR(20) NOT NULL,
    source VARCHAR(20) NOT NULL DEFAULT 'user_input',
    content_text TEXT NOT NULL,
    content_sha256 CHAR(64) NULL,
    token_count INTEGER NULL,
    model_name VARCHAR(120) NULL,
    latency_ms INTEGER NULL,
    risk_level_snapshot VARCHAR(20) NOT NULL DEFAULT 'none',
    is_flagged BOOLEAN NOT NULL DEFAULT FALSE,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (message_seq > 0),
    CHECK (role IN ('user','assistant','system')),
    CHECK (source IN ('user_input','llm','retrieval','system')),
    CHECK (token_count IS NULL OR token_count >= 0),
    CHECK (latency_ms IS NULL OR latency_ms >= 0),
    CHECK (risk_level_snapshot IN ('none','low','medium','high','critical')),
    UNIQUE (session_id, message_seq)
);

CREATE INDEX idx_chat_messages_session_created_at
    ON chat.chat_messages (session_id, created_at);

CREATE INDEX idx_chat_messages_session_seq
    ON chat.chat_messages (session_id, message_seq);

CREATE INDEX idx_chat_messages_role_created_at
    ON chat.chat_messages (role, created_at DESC);

CREATE INDEX idx_chat_messages_flagged
    ON chat.chat_messages (created_at DESC)
    WHERE is_flagged = TRUE;

CREATE TABLE chat.message_references (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    message_id UUID NOT NULL REFERENCES chat.chat_messages(id) ON DELETE CASCADE,
    document_id UUID NOT NULL,
    chunk_id UUID NOT NULL,
    citation_label VARCHAR(50) NULL,
    relevance_score REAL NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (relevance_score IS NULL OR (relevance_score >= 0 AND relevance_score <= 1)),
    UNIQUE (message_id, chunk_id)
);

CREATE INDEX idx_message_references_message_id
    ON chat.message_references (message_id);

CREATE INDEX idx_message_references_document_id
    ON chat.message_references (document_id);

CREATE INDEX idx_message_references_chunk_id
    ON chat.message_references (chunk_id);

CREATE TABLE chat.chat_feedback (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID NOT NULL REFERENCES chat.chat_sessions(id) ON DELETE CASCADE,
    message_id UUID NULL REFERENCES chat.chat_messages(id) ON DELETE SET NULL,
    anonymous_user_id UUID NOT NULL,
    feedback_type VARCHAR(20) NOT NULL,
    rating SMALLINT NULL,
    is_helpful BOOLEAN NULL,
    comment_text TEXT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (feedback_type IN ('message','session')),
    CHECK (rating IS NULL OR (rating BETWEEN 1 AND 5))
);

CREATE INDEX idx_chat_feedback_session_id
    ON chat.chat_feedback (session_id, created_at DESC);

CREATE INDEX idx_chat_feedback_message_id
    ON chat.chat_feedback (message_id);

CREATE INDEX idx_chat_feedback_user_created_at
    ON chat.chat_feedback (anonymous_user_id, created_at DESC);

CREATE TABLE chat.chat_audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    request_id UUID NULL,
    anonymous_user_id UUID NULL,
    session_id UUID NULL,
    action VARCHAR(50) NOT NULL,
    resource_type VARCHAR(50) NOT NULL,
    resource_id UUID NULL,
    status VARCHAR(20) NOT NULL,
    ip_hash CHAR(64) NULL,
    user_agent_hash CHAR(64) NULL,
    details JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (status IN ('success','warning','error','denied'))
);

CREATE INDEX idx_chat_audit_request_id
    ON chat.chat_audit_logs (request_id);

CREATE INDEX idx_chat_audit_user_created_at
    ON chat.chat_audit_logs (anonymous_user_id, created_at DESC);

CREATE INDEX idx_chat_audit_session_created_at
    ON chat.chat_audit_logs (session_id, created_at DESC);

CREATE INDEX idx_chat_audit_action_created_at
    ON chat.chat_audit_logs (action, created_at DESC);

CREATE TABLE knowledge.kb_sources (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source_name VARCHAR(150) NOT NULL,
    source_type VARCHAR(30) NOT NULL,
    origin_uri TEXT NULL,
    owner_unit VARCHAR(120) NULL,
    is_trusted BOOLEAN NOT NULL DEFAULT TRUE,
    status VARCHAR(20) NOT NULL DEFAULT 'active',
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (source_name),
    CHECK (source_type IN ('manual','policy','faq','health_guide','campus_service','emergency_resource','pdf','docx','web_import','other')),
    CHECK (status IN ('active','archived'))
);

CREATE INDEX idx_kb_sources_type_status
    ON knowledge.kb_sources (source_type, status);

CREATE INDEX idx_kb_sources_trusted_status
    ON knowledge.kb_sources (is_trusted, status);

CREATE TABLE knowledge.kb_collections (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    slug VARCHAR(100) NOT NULL,
    name VARCHAR(150) NOT NULL,
    description TEXT NULL,
    language_code VARCHAR(10) NOT NULL DEFAULT 'vi',
    domain_scope VARCHAR(50) NOT NULL DEFAULT 'student_wellbeing',
    status VARCHAR(20) NOT NULL DEFAULT 'active',
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (slug),
    CHECK (status IN ('active','archived'))
);

CREATE INDEX idx_kb_collections_domain_status
    ON knowledge.kb_collections (domain_scope, status);

CREATE TABLE knowledge.kb_documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    collection_id UUID NOT NULL REFERENCES knowledge.kb_collections(id) ON DELETE RESTRICT,
    source_id UUID NOT NULL REFERENCES knowledge.kb_sources(id) ON DELETE RESTRICT,
    external_document_code VARCHAR(100) NULL,
    title VARCHAR(300) NOT NULL,
    summary TEXT NULL,
    source_type VARCHAR(30) NOT NULL,
    document_status VARCHAR(20) NOT NULL DEFAULT 'draft',
    language_code VARCHAR(10) NOT NULL DEFAULT 'vi',
    content_text TEXT NOT NULL,
    content_hash CHAR(64) NOT NULL,
    author_label VARCHAR(120) NULL,
    published_at TIMESTAMPTZ NULL,
    approved_at TIMESTAMPTZ NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    search_vector TSVECTOR GENERATED ALWAYS AS (
        to_tsvector('simple', coalesce(title, '') || ' ' || coalesce(summary, '') || ' ' || coalesce(content_text, ''))
    ) STORED,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    deleted_at TIMESTAMPTZ NULL,
    UNIQUE (external_document_code),
    UNIQUE (source_id, content_hash),
    CHECK (source_type IN ('manual','policy','faq','health_guide','campus_service','emergency_resource','pdf','docx','web_import','other')),
    CHECK (document_status IN ('draft','review','active','archived')),
    CHECK (deleted_at IS NULL OR deleted_at >= created_at)
);

CREATE INDEX idx_kb_documents_collection_status
    ON knowledge.kb_documents (collection_id, document_status);

CREATE INDEX idx_kb_documents_source_created_at
    ON knowledge.kb_documents (source_id, created_at DESC);

CREATE INDEX idx_kb_documents_content_hash
    ON knowledge.kb_documents (content_hash);

CREATE INDEX idx_kb_documents_search_vector
    ON knowledge.kb_documents USING GIN (search_vector);

CREATE TABLE knowledge.kb_document_chunks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    document_id UUID NOT NULL REFERENCES knowledge.kb_documents(id) ON DELETE CASCADE,
    chunk_index INTEGER NOT NULL,
    section_title VARCHAR(200) NULL,
    content_text TEXT NOT NULL,
    token_count INTEGER NOT NULL DEFAULT 0,
    char_count INTEGER NOT NULL DEFAULT 0,
    embedding_provider VARCHAR(50) NULL,
    embedding_model VARCHAR(100) NULL,
    embedding_dim INTEGER NULL,
    vector_backend VARCHAR(20) NOT NULL DEFAULT 'qdrant',
    vector_ref VARCHAR(255) NULL,
    chunk_hash CHAR(64) NOT NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    search_vector TSVECTOR GENERATED ALWAYS AS (
        to_tsvector('simple', coalesce(section_title, '') || ' ' || coalesce(content_text, ''))
    ) STORED,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (document_id, chunk_index),
    UNIQUE (vector_backend, vector_ref),
    CHECK (chunk_index >= 0),
    CHECK (token_count >= 0),
    CHECK (char_count >= 0),
    CHECK (embedding_dim IS NULL OR embedding_dim > 0),
    CHECK (vector_backend IN ('qdrant','pgvector','none'))
);

CREATE INDEX idx_kb_chunks_document_index
    ON knowledge.kb_document_chunks (document_id, chunk_index);

CREATE INDEX idx_kb_chunks_hash
    ON knowledge.kb_document_chunks (chunk_hash);

CREATE INDEX idx_kb_chunks_search_vector
    ON knowledge.kb_document_chunks USING GIN (search_vector);

CREATE TABLE knowledge.kb_indexing_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    collection_id UUID NULL REFERENCES knowledge.kb_collections(id) ON DELETE SET NULL,
    document_id UUID NULL REFERENCES knowledge.kb_documents(id) ON DELETE SET NULL,
    job_type VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'queued',
    requested_by_service VARCHAR(50) NOT NULL DEFAULT 'knowledge-rag-service',
    items_total INTEGER NOT NULL DEFAULT 0,
    items_processed INTEGER NOT NULL DEFAULT 0,
    started_at TIMESTAMPTZ NULL,
    finished_at TIMESTAMPTZ NULL,
    error_message TEXT NULL,
    metrics JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (job_type IN ('index','reindex','delete','sync')),
    CHECK (status IN ('queued','running','success','failed','cancelled')),
    CHECK (items_total >= 0),
    CHECK (items_processed >= 0),
    CHECK (finished_at IS NULL OR started_at IS NULL OR finished_at >= started_at)
);

CREATE INDEX idx_kb_jobs_status_created_at
    ON knowledge.kb_indexing_jobs (status, created_at DESC);

CREATE INDEX idx_kb_jobs_collection_created_at
    ON knowledge.kb_indexing_jobs (collection_id, created_at DESC);

CREATE INDEX idx_kb_jobs_document_created_at
    ON knowledge.kb_indexing_jobs (document_id, created_at DESC);

CREATE TABLE knowledge.kb_retrieval_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    request_id UUID NULL,
    query_hash CHAR(64) NOT NULL,
    query_text_masked TEXT NULL,
    collection_id UUID NULL REFERENCES knowledge.kb_collections(id) ON DELETE SET NULL,
    top_k SMALLINT NOT NULL DEFAULT 5,
    result_count SMALLINT NOT NULL DEFAULT 0,
    reranker_used BOOLEAN NOT NULL DEFAULT FALSE,
    latency_ms INTEGER NOT NULL DEFAULT 0,
    requester_service VARCHAR(50) NOT NULL DEFAULT 'chat-service',
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (top_k > 0),
    CHECK (result_count >= 0),
    CHECK (latency_ms >= 0)
);

CREATE INDEX idx_kb_retrieval_collection_created_at
    ON knowledge.kb_retrieval_logs (collection_id, created_at DESC);

CREATE INDEX idx_kb_retrieval_request_id
    ON knowledge.kb_retrieval_logs (request_id);

CREATE TABLE user_mood.user_profiles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_user_id UUID NOT NULL,
    profile_status VARCHAR(20) NOT NULL DEFAULT 'active',
    platform_last_seen VARCHAR(20) NOT NULL DEFAULT 'unknown',
    locale VARCHAR(10) NOT NULL DEFAULT 'vi-VN',
    timezone VARCHAR(50) NULL,
    first_seen_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    last_seen_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    withdrawn_at TIMESTAMPTZ NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    deleted_at TIMESTAMPTZ NULL,
    UNIQUE (anonymous_user_id),
    CHECK (profile_status IN ('active','withdrawn','blocked','deleted')),
    CHECK (platform_last_seen IN ('web','app','unknown')),
    CHECK (withdrawn_at IS NULL OR withdrawn_at >= first_seen_at),
    CHECK (deleted_at IS NULL OR deleted_at >= created_at)
);

CREATE INDEX idx_user_profiles_status_last_seen
    ON user_mood.user_profiles (profile_status, last_seen_at DESC);

CREATE TABLE user_mood.consent_records (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_user_id UUID NOT NULL,
    consent_type VARCHAR(30) NOT NULL,
    consent_version VARCHAR(30) NOT NULL,
    is_granted BOOLEAN NOT NULL,
    granted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    revoked_at TIMESTAMPTZ NULL,
    acquisition_method VARCHAR(20) NOT NULL DEFAULT 'checkbox',
    channel VARCHAR(20) NOT NULL DEFAULT 'web',
    ip_hash CHAR(64) NULL,
    user_agent_hash CHAR(64) NULL,
    evidence JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (consent_type IN ('privacy','terms','research','mood_tracking')),
    CHECK (acquisition_method IN ('checkbox','api','import')),
    CHECK (channel IN ('web','app')),
    CHECK (revoked_at IS NULL OR revoked_at >= granted_at)
);

CREATE INDEX idx_consent_records_user_granted_at
    ON user_mood.consent_records (anonymous_user_id, granted_at DESC);

CREATE INDEX idx_consent_records_type_version
    ON user_mood.consent_records (consent_type, consent_version);

CREATE UNIQUE INDEX uq_active_consent_per_type
    ON user_mood.consent_records (anonymous_user_id, consent_type)
    WHERE is_granted = TRUE AND revoked_at IS NULL;

CREATE TABLE user_mood.mood_entries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_user_id UUID NOT NULL,
    entry_type VARCHAR(20) NOT NULL DEFAULT 'checkin',
    mood_level SMALLINT NOT NULL,
    stress_level SMALLINT NOT NULL,
    energy_level SMALLINT NOT NULL,
    sleep_quality SMALLINT NULL,
    note_text_masked TEXT NULL,
    tags JSONB NOT NULL DEFAULT '[]'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (entry_type IN ('checkin','journal','post_chat')),
    CHECK (mood_level BETWEEN 1 AND 5),
    CHECK (stress_level BETWEEN 1 AND 5),
    CHECK (energy_level BETWEEN 1 AND 5),
    CHECK (sleep_quality IS NULL OR sleep_quality BETWEEN 1 AND 5)
);

CREATE INDEX idx_mood_entries_user_created_at
    ON user_mood.mood_entries (anonymous_user_id, created_at DESC);

CREATE INDEX idx_mood_entries_created_at
    ON user_mood.mood_entries (created_at DESC);

CREATE TABLE user_mood.assessment_templates (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    template_code VARCHAR(50) NOT NULL,
    template_name VARCHAR(150) NOT NULL,
    assessment_type VARCHAR(20) NOT NULL,
    version VARCHAR(20) NOT NULL,
    questions_json JSONB NOT NULL,
    scoring_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    status VARCHAR(20) NOT NULL DEFAULT 'active',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (template_code, version),
    CHECK (assessment_type IN ('stress','anxiety','wellbeing')),
    CHECK (status IN ('active','inactive','archived'))
);

CREATE INDEX idx_assessment_templates_code_status
    ON user_mood.assessment_templates (template_code, status);

CREATE TABLE user_mood.assessment_attempts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_user_id UUID NOT NULL,
    template_id UUID NOT NULL REFERENCES user_mood.assessment_templates(id) ON DELETE RESTRICT,
    status VARCHAR(20) NOT NULL DEFAULT 'started',
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    completed_at TIMESTAMPTZ NULL,
    raw_score INTEGER NULL,
    normalized_score SMALLINT NULL,
    result_level VARCHAR(20) NULL,
    recommended_action VARCHAR(30) NULL,
    summary_text TEXT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (status IN ('started','completed','abandoned')),
    CHECK (normalized_score IS NULL OR normalized_score BETWEEN 0 AND 100),
    CHECK (result_level IS NULL OR result_level IN ('low','moderate','high','severe')),
    CHECK (recommended_action IS NULL OR recommended_action IN ('self_help','monitor','chat_support','emergency_redirect')),
    CHECK (completed_at IS NULL OR completed_at >= started_at)
);

CREATE INDEX idx_assessment_attempts_user_created_at
    ON user_mood.assessment_attempts (anonymous_user_id, created_at DESC);

CREATE INDEX idx_assessment_attempts_template_created_at
    ON user_mood.assessment_attempts (template_id, created_at DESC);

CREATE INDEX idx_assessment_attempts_status_created_at
    ON user_mood.assessment_attempts (status, created_at DESC);

CREATE TABLE user_mood.assessment_responses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    attempt_id UUID NOT NULL REFERENCES user_mood.assessment_attempts(id) ON DELETE CASCADE,
    question_code VARCHAR(50) NOT NULL,
    question_order SMALLINT NOT NULL,
    answer_value SMALLINT NOT NULL,
    score_value SMALLINT NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (attempt_id, question_code),
    CHECK (question_order > 0)
);

CREATE INDEX idx_assessment_responses_attempt_id
    ON user_mood.assessment_responses (attempt_id);

CREATE TABLE user_mood.wellbeing_snapshots (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_user_id UUID NOT NULL,
    source_type VARCHAR(20) NOT NULL,
    snapshot_date DATE NOT NULL,
    wellbeing_score SMALLINT NOT NULL,
    stress_band VARCHAR(20) NULL,
    anxiety_band VARCHAR(20) NULL,
    mood_trend VARCHAR(20) NULL,
    recommendations JSONB NOT NULL DEFAULT '[]'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (anonymous_user_id, snapshot_date, source_type),
    CHECK (source_type IN ('mood','assessment','combined')),
    CHECK (wellbeing_score BETWEEN 0 AND 100),
    CHECK (stress_band IS NULL OR stress_band IN ('low','moderate','high','severe')),
    CHECK (anxiety_band IS NULL OR anxiety_band IN ('low','moderate','high','severe')),
    CHECK (mood_trend IS NULL OR mood_trend IN ('down','stable','up'))
);

CREATE INDEX idx_wellbeing_snapshots_user_date
    ON user_mood.wellbeing_snapshots (anonymous_user_id, snapshot_date DESC);

CREATE TABLE user_mood.privacy_event_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_user_id UUID NOT NULL,
    request_id UUID NULL,
    event_type VARCHAR(30) NOT NULL,
    status VARCHAR(20) NOT NULL,
    reason TEXT NULL,
    performed_by VARCHAR(20) NOT NULL,
    details JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (event_type IN ('consent_revoked','withdraw_requested','erase_requested','erase_completed','export_requested','retention_purged')),
    CHECK (status IN ('queued','processing','completed','failed')),
    CHECK (performed_by IN ('user','system','admin'))
);

CREATE INDEX idx_privacy_events_user_created_at
    ON user_mood.privacy_event_logs (anonymous_user_id, created_at DESC);

CREATE INDEX idx_privacy_events_type_created_at
    ON user_mood.privacy_event_logs (event_type, created_at DESC);

CREATE INDEX idx_privacy_events_request_id
    ON user_mood.privacy_event_logs (request_id);

CREATE TABLE risk.risk_rules (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    rule_code VARCHAR(50) NOT NULL,
    rule_name VARCHAR(150) NOT NULL,
    category VARCHAR(30) NOT NULL,
    detector_type VARCHAR(20) NOT NULL,
    pattern_text TEXT NULL,
    threshold_score SMALLINT NULL,
    severity_weight SMALLINT NOT NULL,
    action_policy VARCHAR(30) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'active',
    version VARCHAR(20) NOT NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (rule_code, version),
    CHECK (category IN ('suicide','self_harm','violence','panic','abuse','distress_general')),
    CHECK (detector_type IN ('keyword','pattern','ml_score','hybrid')),
    CHECK (threshold_score IS NULL OR threshold_score BETWEEN 0 AND 100),
    CHECK (severity_weight BETWEEN 1 AND 100),
    CHECK (action_policy IN ('flag_only','show_warning','open_incident','force_redirect')),
    CHECK (status IN ('active','inactive','archived'))
);

CREATE INDEX idx_risk_rules_category_status
    ON risk.risk_rules (category, status);

CREATE INDEX idx_risk_rules_detector_status
    ON risk.risk_rules (detector_type, status);

CREATE TABLE risk.risk_screenings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_user_id UUID NULL,
    session_id UUID NULL,
    message_id UUID NULL,
    screening_source VARCHAR(20) NOT NULL,
    input_hash CHAR(64) NOT NULL,
    input_excerpt_masked TEXT NULL,
    model_version VARCHAR(100) NULL,
    rule_bundle_version VARCHAR(50) NULL,
    risk_score SMALLINT NOT NULL,
    risk_level VARCHAR(20) NOT NULL,
    confidence_score SMALLINT NULL,
    decision JSONB NOT NULL DEFAULT '{}'::jsonb,
    screened_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (screening_source IN ('chat_message','mood_assessment','manual_review')),
    CHECK (risk_score BETWEEN 0 AND 100),
    CHECK (confidence_score IS NULL OR confidence_score BETWEEN 0 AND 100),
    CHECK (risk_level IN ('none','low','medium','high','critical'))
);

CREATE INDEX idx_risk_screenings_message_id
    ON risk.risk_screenings (message_id);

CREATE INDEX idx_risk_screenings_session_screened_at
    ON risk.risk_screenings (session_id, screened_at DESC);

CREATE INDEX idx_risk_screenings_user_screened_at
    ON risk.risk_screenings (anonymous_user_id, screened_at DESC);

CREATE INDEX idx_risk_screenings_level_screened_at
    ON risk.risk_screenings (risk_level, screened_at DESC);

CREATE TABLE risk.risk_signals (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    screening_id UUID NOT NULL REFERENCES risk.risk_screenings(id) ON DELETE CASCADE,
    rule_id UUID NULL REFERENCES risk.risk_rules(id) ON DELETE SET NULL,
    signal_type VARCHAR(20) NOT NULL,
    signal_label VARCHAR(100) NOT NULL,
    matched_text_masked TEXT NULL,
    score SMALLINT NULL,
    position_start INTEGER NULL,
    position_end INTEGER NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (signal_type IN ('keyword','pattern','ml','context')),
    CHECK (score IS NULL OR score BETWEEN 0 AND 100),
    CHECK (position_start IS NULL OR position_start >= 0),
    CHECK (
        position_end IS NULL OR position_start IS NULL OR position_end >= position_start
    )
);

CREATE INDEX idx_risk_signals_screening_id
    ON risk.risk_signals (screening_id);

CREATE INDEX idx_risk_signals_rule_id
    ON risk.risk_signals (rule_id);

CREATE TABLE risk.risk_incidents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    anonymous_user_id UUID NULL,
    session_id UUID NULL,
    trigger_screening_id UUID NOT NULL REFERENCES risk.risk_screenings(id) ON DELETE RESTRICT,
    latest_screening_id UUID NULL REFERENCES risk.risk_screenings(id) ON DELETE SET NULL,
    incident_type VARCHAR(30) NOT NULL,
    highest_risk_level VARCHAR(20) NOT NULL,
    incident_status VARCHAR(20) NOT NULL DEFAULT 'open',
    first_detected_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    last_detected_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    resolution_note TEXT NULL,
    resolved_at TIMESTAMPTZ NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (incident_type IN ('suicide','self_harm','violence','panic','abuse','distress_general')),
    CHECK (highest_risk_level IN ('medium','high','critical')),
    CHECK (incident_status IN ('open','escalated','monitoring','closed','false_positive')),
    CHECK (last_detected_at >= first_detected_at),
    CHECK (resolved_at IS NULL OR resolved_at >= first_detected_at)
);

CREATE INDEX idx_risk_incidents_user_created_at
    ON risk.risk_incidents (anonymous_user_id, created_at DESC);

CREATE INDEX idx_risk_incidents_session_created_at
    ON risk.risk_incidents (session_id, created_at DESC);

CREATE INDEX idx_risk_incidents_status_created_at
    ON risk.risk_incidents (incident_status, created_at DESC);

CREATE INDEX idx_risk_incidents_level_created_at
    ON risk.risk_incidents (highest_risk_level, created_at DESC);

CREATE TABLE risk.escalation_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    incident_id UUID NOT NULL REFERENCES risk.risk_incidents(id) ON DELETE CASCADE,
    escalation_channel VARCHAR(30) NOT NULL,
    destination_code VARCHAR(100) NOT NULL,
    message_template_version VARCHAR(30) NULL,
    escalation_status VARCHAR(20) NOT NULL DEFAULT 'pending',
    payload JSONB NOT NULL DEFAULT '{}'::jsonb,
    sent_at TIMESTAMPTZ NULL,
    acknowledged_at TIMESTAMPTZ NULL,
    failure_reason TEXT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (escalation_channel IN ('ui_banner','hotline','campus_referral','email_stub','sms_stub','webhook')),
    CHECK (escalation_status IN ('pending','sent','acknowledged','failed','dismissed')),
    CHECK (acknowledged_at IS NULL OR sent_at IS NULL OR acknowledged_at >= sent_at)
);

CREATE INDEX idx_escalation_logs_incident_created_at
    ON risk.escalation_logs (incident_id, created_at DESC);

CREATE INDEX idx_escalation_logs_status_created_at
    ON risk.escalation_logs (escalation_status, created_at DESC);

CREATE TABLE risk.risk_audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    request_id UUID NULL,
    anonymous_user_id UUID NULL,
    session_id UUID NULL,
    incident_id UUID NULL,
    action VARCHAR(50) NOT NULL,
    status VARCHAR(20) NOT NULL,
    details JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (status IN ('success','warning','error','denied'))
);

CREATE INDEX idx_risk_audit_request_id
    ON risk.risk_audit_logs (request_id);

CREATE INDEX idx_risk_audit_user_created_at
    ON risk.risk_audit_logs (anonymous_user_id, created_at DESC);

CREATE INDEX idx_risk_audit_incident_created_at
    ON risk.risk_audit_logs (incident_id, created_at DESC);

CREATE INDEX idx_risk_audit_action_created_at
    ON risk.risk_audit_logs (action, created_at DESC);


SELECT schema_name
FROM information_schema.schemata
WHERE schema_name IN ('chat', 'knowledge', 'user_mood', 'risk');


SELECT table_schema, table_name
FROM information_schema.tables
WHERE table_schema IN ('chat', 'knowledge', 'user_mood', 'risk')
ORDER BY table_schema, table_name;

CREATE SCHEMA IF NOT EXISTS auth;

CREATE TABLE auth.users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) NOT NULL,
    email_normalized VARCHAR(255) GENERATED ALWAYS AS (lower(trim(email))) STORED,
    password_hash TEXT NOT NULL,
    full_name VARCHAR(150) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user',
    account_status VARCHAR(20) NOT NULL DEFAULT 'active',
    is_email_verified BOOLEAN NOT NULL DEFAULT FALSE,
    last_login_at TIMESTAMPTZ NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    deleted_at TIMESTAMPTZ NULL,
    UNIQUE (email_normalized),
    CHECK (role IN ('user','admin')),
    CHECK (account_status IN ('active','blocked','disabled','deleted')),
    CHECK (deleted_at IS NULL OR deleted_at >= created_at)
);

CREATE INDEX idx_auth_users_status_created_at
    ON auth.users (account_status, created_at DESC);

CREATE INDEX idx_auth_users_last_login_at
    ON auth.users (last_login_at DESC);

CREATE TABLE auth.user_identity_links (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    anonymous_user_id UUID NOT NULL REFERENCES user_mood.user_profiles(anonymous_user_id) ON DELETE RESTRICT,
    linked_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    is_primary BOOLEAN NOT NULL DEFAULT TRUE,
    UNIQUE (user_id),
    UNIQUE (anonymous_user_id)
);

CREATE INDEX idx_user_identity_links_user_id
    ON auth.user_identity_links (user_id);

CREATE INDEX idx_user_identity_links_anonymous_user_id
    ON auth.user_identity_links (anonymous_user_id);

CREATE TABLE auth.refresh_tokens (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    token_hash CHAR(64) NOT NULL,
    device_label VARCHAR(100) NULL,
    issued_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    expires_at TIMESTAMPTZ NOT NULL,
    revoked_at TIMESTAMPTZ NULL,
    replaced_by_token_id UUID NULL REFERENCES auth.refresh_tokens(id) ON DELETE SET NULL,
    ip_hash CHAR(64) NULL,
    user_agent_hash CHAR(64) NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    UNIQUE (token_hash),
    CHECK (expires_at > issued_at),
    CHECK (revoked_at IS NULL OR revoked_at >= issued_at)
);

CREATE INDEX idx_refresh_tokens_user_expires_at
    ON auth.refresh_tokens (user_id, expires_at DESC);

CREATE INDEX idx_refresh_tokens_active
    ON auth.refresh_tokens (user_id, revoked_at, expires_at DESC);

CREATE TABLE auth.auth_audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NULL REFERENCES auth.users(id) ON DELETE SET NULL,
    anonymous_user_id UUID NULL,
    event_type VARCHAR(30) NOT NULL,
    event_status VARCHAR(20) NOT NULL,
    request_id UUID NULL,
    ip_hash CHAR(64) NULL,
    user_agent_hash CHAR(64) NULL,
    details JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (event_type IN ('register','login_success','login_failed','logout','refresh','password_change','account_blocked')),
    CHECK (event_status IN ('success','failed','warning'))
);

CREATE INDEX idx_auth_audit_user_created_at
    ON auth.auth_audit_logs (user_id, created_at DESC);

CREATE INDEX idx_auth_audit_anonymous_created_at
    ON auth.auth_audit_logs (anonymous_user_id, created_at DESC);

CREATE INDEX idx_auth_audit_event_created_at
    ON auth.auth_audit_logs (event_type, created_at DESC);


CREATE TABLE auth.email_verification_tokens (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    token_hash VARCHAR(255) NOT NULL,
    expires_at TIMESTAMPTZ NOT NULL,
    used_at TIMESTAMPTZ NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (token_hash),
    CHECK (used_at IS NULL OR used_at >= created_at)
);

CREATE INDEX idx_email_verification_tokens_user_id
    ON auth.email_verification_tokens (user_id);

CREATE INDEX idx_email_verification_tokens_expires_at
    ON auth.email_verification_tokens (expires_at DESC);

	SELECT table_schema, table_name
FROM information_schema.tables
WHERE table_schema = 'auth'
ORDER BY table_name;