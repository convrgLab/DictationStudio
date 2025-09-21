"""Demo data seeding script."""

import json
import sys
import os

# Add the parent directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from apps.api.db import get_db_session
from apps.api.models.workspace import Workspace
from apps.api.models.project import Project
from apps.api.models.folder import Folder
from apps.api.models.tag import Tag
from apps.api.models.document import Document
from apps.api.models.doc_tag import DocumentTag
from apps.api.models.transcript import Transcript
from apps.api.models.share import Share
from apps.api.utils.ids import uuid4_str


def seed_demo_data():
    """Seed demo data."""
    with get_db_session() as db:
        # Create default workspace
        workspace = Workspace(name="Personal")
        db.add(workspace)
        db.flush()  # Get the ID
        
        # Create projects
        founder_notes = Project(
            workspace_id=workspace.id,
            name="Founder Notes",
            color="#2563eb"
        )
        research = Project(
            workspace_id=workspace.id,
            name="Research",
            color="#10b981"
        )
        db.add_all([founder_notes, research])
        db.flush()
        
        # Create folders
        folders = [
            Folder(project_id=founder_notes.id, name="Ideas"),
            Folder(project_id=founder_notes.id, name="Meetings"),
            Folder(project_id=research.id, name="Papers"),
            Folder(project_id=research.id, name="Notes"),
        ]
        db.add_all(folders)
        db.flush()
        
        # Create tags
        tags = [
            Tag(workspace_id=workspace.id, name="idea", color="#f59e0b"),
            Tag(workspace_id=workspace.id, name="meeting", color="#8b5cf6"),
            Tag(workspace_id=workspace.id, name="draft", color="#6b7280"),
            Tag(workspace_id=workspace.id, name="german", color="#dc2626"),
            Tag(workspace_id=workspace.id, name="important", color="#ef4444"),
        ]
        db.add_all(tags)
        db.flush()
        
        # Create documents
        documents = [
            Document(
                project_id=founder_notes.id,
                folder_id=folders[0].id,
                title="Startup Idea: AI-Powered Dictation",
                content="# AI-Powered Dictation Studio\n\nThis is my vision for a local-first dictation application that respects privacy while providing powerful AI assistance.\n\n## Key Features\n- Local STT processing\n- AI refinement and summarization\n- Document versioning\n- Public sharing\n\n## Market Opportunity\n- Growing remote work trend\n- Privacy concerns with cloud services\n- Need for better writing tools",
                language="en",
                status="draft",
                word_count=85,
                reading_mins=1
            ),
            Document(
                project_id=founder_notes.id,
                folder_id=folders[1].id,
                title="Team Meeting Notes - Product Planning",
                content="# Product Planning Meeting\n\n**Date:** 2024-01-15\n**Attendees:** Team leads, Product Manager\n\n## Discussion Points\n\n### Feature Prioritization\n1. Core dictation functionality\n2. AI integration\n3. Document management\n4. Sharing capabilities\n\n### Technical Decisions\n- Use FastAPI for backend\n- Next.js for frontend\n- SQLite for development, Postgres for production\n- Local-first architecture",
                language="en",
                status="published",
                word_count=67,
                reading_mins=1
            ),
            Document(
                project_id=research.id,
                folder_id=folders[2].id,
                title="Speech-to-Text Technology Overview",
                content="# Speech-to-Text Technology Overview\n\n## Current State\n\n### Commercial Solutions\n- Google Speech-to-Text\n- Azure Speech Services\n- AWS Transcribe\n\n### Open Source Alternatives\n- Whisper (OpenAI)\n- DeepSpeech (Mozilla)\n- wav2vec2 (Facebook)\n\n## Privacy Considerations\n\nMost commercial solutions send audio data to cloud servers, raising privacy concerns for sensitive content.",
                language="en",
                status="draft",
                word_count=78,
                reading_mins=1
            ),
            Document(
                project_id=research.id,
                folder_id=folders[3].id,
                title="Datenschutz in der KI-Entwicklung",
                content="# Datenschutz in der KI-Entwicklung\n\n## Einführung\n\nDie Entwicklung von KI-Systemen wirft wichtige Fragen zum Datenschutz auf.\n\n## Lokale Verarbeitung\n\n- Keine Datenübertragung an externe Server\n- Vollständige Kontrolle über persönliche Informationen\n- Compliance mit DSGVO\n\n## Herausforderungen\n\n- Höhere Hardwareanforderungen\n- Komplexere Implementierung\n- Begrenzte Modellgrößen",
                language="de",
                status="draft",
                word_count=65,
                reading_mins=1
            ),
        ]
        db.add_all(documents)
        db.flush()
        
        # Create document-tag associations
        doc_tags = [
            DocumentTag(document_id=documents[0].id, tag_id=tags[0].id),  # idea
            DocumentTag(document_id=documents[0].id, tag_id=tags[2].id),  # draft
            DocumentTag(document_id=documents[1].id, tag_id=tags[1].id),  # meeting
            DocumentTag(document_id=documents[1].id, tag_id=tags[4].id),  # important
            DocumentTag(document_id=documents[2].id, tag_id=tags[2].id),  # draft
            DocumentTag(document_id=documents[3].id, tag_id=tags[2].id),  # draft
            DocumentTag(document_id=documents[3].id, tag_id=tags[3].id),  # german
        ]
        db.add_all(doc_tags)
        
        # Create a transcript
        transcript_segments = [
            {"t0": 0.0, "t1": 3.5, "text": "This is a demo transcript for testing purposes."},
            {"t0": 3.5, "t1": 7.2, "text": "The speech-to-text system is working correctly."},
            {"t0": 7.2, "t1": 11.8, "text": "We can now process audio files locally without sending data to external servers."},
        ]
        
        transcript = Transcript(
            project_id=founder_notes.id,
            folder_id=folders[1].id,
            title="Demo Audio Transcription",
            language="en",
            audio_path="demo/transcript_001/audio.wav",
            engine="whisper_cpp",
            segments=json.dumps(transcript_segments)
        )
        db.add(transcript)
        
        # Create a share for one document
        share = Share(
            document_id=documents[1].id,
            slug="team-meeting-notes",
            enabled=True
        )
        db.add(share)
        
        db.commit()
        
        print("Demo data seeded successfully!")
        print(f"Created:")
        print(f"- 1 workspace: {workspace.name}")
        print(f"- 2 projects: {founder_notes.name}, {research.name}")
        print(f"- 4 folders")
        print(f"- 5 tags")
        print(f"- 4 documents")
        print(f"- 1 transcript")
        print(f"- 1 share")


if __name__ == "__main__":
    seed_demo_data()
