# Dictation Studio

A local-first, privacy-focused dictation and document management application built with FastAPI and Next.js. Transform your voice into organized, searchable documents with the power of local AI.

![Dictation Studio](https://img.shields.io/badge/Status-Production%20Ready-green)
![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Next.js](https://img.shields.io/badge/Next.js-14-black)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🚀 Current Features (Fully Implemented)

### 🎤 Speech-to-Text (STT)
- ✅ **Live Audio Recording**: Real-time microphone recording with browser MediaRecorder API
- ✅ **Audio File Upload**: Support for .wav, .mp3, .m4a, .mp4 files
- ✅ **Local Transcription**: Web Speech API for real-time transcription during recording
- ✅ **Audio Playback**: Synchronized audio player with transcript navigation
- ✅ **Complete Transcription Capture**: Full transcript saved regardless of modal scroll

### 🧠 AI Assistant (Local LLM via Ollama)
- ✅ **AI Chat Interface**: Context-aware chat panel with document context
- ✅ **Text Refinement**: Improve grammar, punctuation, and readability with style options
- ✅ **Summarization**: Generate concise summaries with customizable word limits
- ✅ **Translation**: Multi-language support (English, German, French)
- ✅ **Tag Extraction**: Automatic tag generation from document content
- ✅ **Style Choices**: Neutral, formal, casual, blog, academic writing styles
- ✅ **Ollama Integration**: Local llama3.2 model for complete privacy

### 📄 Document Management
- ✅ **Rich Text Editor**: Tiptap-based editor with Markdown preview
- ✅ **Auto-save**: Automatic document saving with configurable intervals
- ✅ **Word Count & Reading Time**: Real-time metrics display
- ✅ **Document CRUD**: Create, read, update, delete operations
- ✅ **Document Duplication**: Clone existing documents
- ✅ **Document Versions**: Snapshot and restore functionality
- ✅ **Tagging System**: Create, assign, and manage tags with colors
- ✅ **Hierarchical Organization**: Workspaces → Projects → Folders structure

### 🔍 Search & Navigation
- ✅ **Global Search**: Search across documents, projects, and tags
- ✅ **Real-time Filtering**: Dynamic search results with keyboard navigation
- ✅ **Document Navigation**: Click-to-open document cards
- ✅ **Sidebar Navigation**: Hierarchical project and folder browsing

### 🎨 User Interface
- ✅ **Modern Design**: Clean, Notion-inspired interface
- ✅ **Dark/Light Themes**: Persistent theme switching
- ✅ **Responsive Design**: Mobile, tablet, and desktop support
- ✅ **Accessibility**: Keyboard navigation and ARIA labels
- ✅ **AI Sidebar**: Toggleable AI assistant with robot icon
- ✅ **Modal System**: Intuitive modal dialogs for all operations

### 🔒 Security & Privacy
- ✅ **Local-First**: All processing happens locally
- ✅ **API Key Authentication**: X-API-Key header authentication
- ✅ **Rate Limiting**: Request throttling and abuse prevention
- ✅ **File Upload Limits**: Configurable size constraints
- ✅ **Input Sanitization**: Safe filename and content handling

### 📊 Analytics & Metrics
- ✅ **Dashboard**: Overview of documents, word counts, and reading time
- ✅ **Productivity Metrics**: Total documents, average words per document
- ✅ **Recent Activity**: Latest documents and quick access
- ✅ **Real-time Updates**: Dynamic metric calculations

### 🗄️ Data Management
- ✅ **Local Storage**: SQLite database with IndexedDB for audio
- ✅ **Data Persistence**: Documents and settings survive browser refreshes
- ✅ **Audio Storage**: Efficient IndexedDB storage for audio files
- ✅ **Export Ready**: Database structure supports future export features

## 🛠️ Technology Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy 2.0**: Python SQL toolkit and Object-Relational Mapping
- **Alembic**: Database migration tool
- **Pydantic v2**: Data validation and settings management
- **Ollama**: Local LLM integration with llama3.2
- **Web Speech API**: Real-time speech recognition

### Frontend
- **Next.js 14**: React framework with App Router
- **TypeScript**: Type-safe JavaScript development
- **Tailwind CSS**: Utility-first CSS framework
- **shadcn/ui**: Modern UI component library
- **Zustand**: Lightweight state management
- **Tiptap**: Rich text editor framework
- **Framer Motion**: Animation library

### Database & Storage
- **SQLite**: Default database (PostgreSQL supported)
- **IndexedDB**: Browser-based audio storage
- **LocalStorage**: Settings and preferences persistence

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Ollama (for AI features)

### Easy Setup (Recommended)

1. **Clone and setup environment:**
   ```bash
   git clone <repository-url>
   cd dictationStudio
   make setup
   ```

2. **Start Ollama (for AI features):**
   ```bash
   ollama serve
   ollama pull llama3.2
   ```

3. **Start the entire application:**
   ```bash
   ./start.sh
   ```

4. **Access the application:**
   - Frontend: http://localhost:3000 (or auto-assigned port)
   - API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Manual Setup (Alternative)

1. **Setup environment:**
   ```bash
   make setup
   ```

2. **Run the API:**
   ```bash
   make run
   ```

3. **Run the frontend:**
   ```bash
   cd apps/web
   npm run dev
   ```

### Database Setup
```bash
make migrate    # Run database migrations
make seed       # Add demo data (optional)
```

## 📁 Project Structure

```
dictationStudio/
├── apps/
│   ├── api/                    # FastAPI backend
│   │   ├── models/            # SQLAlchemy models
│   │   ├── routes/            # API endpoints
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── services/          # Business logic
│   │   └── utils/             # Utility functions
│   └── web/                   # Next.js frontend
│       ├── src/
│       │   ├── app/           # App Router pages
│       │   ├── components/    # React components
│       │   ├── lib/           # Utilities and stores
│       │   └── types/         # TypeScript types
├── alembic/                   # Database migrations
├── storage/                   # File storage (gitignored)
└── tests/                     # Test suites
```

## 🧪 Testing

### Backend Testing
```bash
make test-api
```

### Frontend Testing
```bash
make test-web
```

### End-to-End Testing
```bash
make test-e2e
```

### Coverage Report
```bash
make cov
```

## ⚙️ Configuration

Copy `env.example` to `.env` and adjust settings:

```bash
cp env.example .env
```

Key settings:
- `DATABASE_URL`: Database connection string
- `API_KEY`: Optional API key for authentication
- `OLLAMA_URL`: Ollama server URL
- `STT_BACKEND`: Speech-to-text backend
- `MAX_UPLOAD_MB`: Maximum file upload size
- `RATE_LIMIT_PER_MIN`: Rate limiting configuration

## 🔮 Future Development (Planned Features)

### 📤 Import & Export
- 🔄 **Markdown Import**: Import multiple .md files as documents
- 🔄 **PDF Export**: Export documents as formatted PDFs
- 🔄 **Backup Export**: Export all documents as .zip archive
- 🔄 **Transcript Export**: Export transcript segments with timecodes

### 🌍 Public Sharing
- 🔄 **Public Links**: Generate shareable read-only URLs
- 🔄 **Blog-style Sharing**: Public document viewing interface
- 🔄 **Link Management**: Enable/disable sharing with 404 fallback

### 📊 Advanced Analytics
- 🔄 **Activity Charts**: Words written per day visualization
- 🔄 **Tag Cloud**: Weighted tag frequency display
- 🔄 **Productivity Streaks**: Writing streak tracking
- 🔄 **Export Analytics**: Detailed productivity reports

### 🎯 Enhanced AI Features
- 🔄 **Context-aware Chat**: AI understands current document context
- 🔄 **Smart Suggestions**: AI-powered writing suggestions
- 🔄 **Content Analysis**: Sentiment and readability analysis
- 🔄 **Custom Prompts**: User-defined AI interaction templates

### 🔧 Advanced Document Features
- 🔄 **Collaborative Editing**: Real-time multi-user editing
- 🔄 **Comments & Annotations**: Document collaboration tools
- 🔄 **Advanced Search**: Full-text search with filters
- 🔄 **Document Templates**: Pre-built document structures

### 🎨 UI/UX Enhancements
- 🔄 **Drag & Drop**: Reorder documents and folders
- 🔄 **Keyboard Shortcuts**: Power user navigation
- 🔄 **Custom Themes**: User-defined color schemes
- 🔄 **Mobile App**: Native mobile applications

### 🔒 Enterprise Features
- 🔄 **User Management**: Multi-user authentication
- 🔄 **Role-based Access**: Permission management
- 🔄 **Audit Logs**: Activity tracking and compliance
- 🔄 **Backup & Sync**: Cloud backup options

### 🧪 Advanced Testing
- 🔄 **Playwright E2E**: Comprehensive end-to-end testing
- 🔄 **Accessibility Testing**: WCAG compliance validation
- 🔄 **Performance Testing**: Load and stress testing
- 🔄 **Security Testing**: Vulnerability assessment

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Workflow
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework
- [Next.js](https://nextjs.org/) - React framework
- [Ollama](https://ollama.ai/) - Local LLM server
- [shadcn/ui](https://ui.shadcn.com/) - UI components
- [Tiptap](https://tiptap.dev/) - Rich text editor

## 📞 Support

- 📧 Email: [your-email@example.com]
- 🐛 Issues: [GitHub Issues](https://github.com/your-username/dictationStudio/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/your-username/dictationStudio/discussions)

---

**Made with ❤️ for privacy-conscious writers and content creators.**