"""
Sistema de banco de dados PostgreSQL para QR Code Jacking TCC
============================================================

Gerencia conexões, modelos e operações do banco de dados usando SQLAlchemy.
"""

from datetime import datetime
from uuid import uuid4

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    create_engine,
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session as SQLAlchemySession
from sqlalchemy.orm import relationship, sessionmaker

# from sqlalchemy.dialects.postgresql import UUID  # Comentado para SQLite
from .config import settings

# Base para modelos SQLAlchemy
Base = declarative_base()

# Engine e Session do banco de dados
# Usar SQLite para desenvolvimento, PostgreSQL para produção
if settings.database.url.startswith("postgresql"):
    try:
        engine = create_engine(
            settings.database.url,
            echo=settings.database.echo,
            pool_pre_ping=True,
            pool_recycle=300,
        )
        # Testar conexão
        with engine.connect() as conn:
            conn.execute("SELECT 1")
    except Exception as e:
        print(f"[AVISO] PostgreSQL não disponível, usando SQLite: {e}")
        engine = create_engine(
            "sqlite:///./screenshots.db", echo=settings.database.echo
        )
else:
    engine = create_engine(settings.database.url, echo=settings.database.echo)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Device(Base):
    """Modelo para dispositivos conectados."""

    __tablename__ = "devices"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid4()))
    device_id = Column(String(255), unique=True, nullable=False, index=True)
    ip_address = Column(String(45), nullable=False, index=True)
    user_agent = Column(Text)
    device_type = Column(String(100))
    os_version = Column(String(100))
    browser_version = Column(String(100))
    screen_resolution = Column(String(20))
    consent_given = Column(Boolean, default=False)
    consent_timestamp = Column(DateTime)
    first_seen = Column(DateTime, default=datetime.utcnow)
    last_seen = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)

    # Relacionamentos
    screenshots = relationship(
        "Screenshot", back_populates="device", cascade="all, delete-orphan"
    )
    sessions = relationship(
        "Session", back_populates="device", cascade="all, delete-orphan"
    )

    # Índices
    __table_args__ = (
        Index("idx_device_ip", "ip_address"),
        Index("idx_device_active", "is_active"),
        Index("idx_device_consent", "consent_given"),
    )


class Screenshot(Base):
    """Modelo para screenshots capturados."""

    __tablename__ = "screenshots"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid4()))
    device_id = Column(String(36), ForeignKey("devices.id"), nullable=False)
    filename = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(Integer)
    width = Column(Integer)
    height = Column(Integer)
    format = Column(String(10), default="PNG")
    quality = Column(Integer, default=85)
    captured_at = Column(DateTime, default=datetime.utcnow)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    is_processed = Column(Boolean, default=False)

    # Relacionamentos
    device = relationship("Device", back_populates="screenshots")

    # Índices
    __table_args__ = (
        Index("idx_screenshot_device", "device_id"),
        Index("idx_screenshot_captured", "captured_at"),
        Index("idx_screenshot_processed", "is_processed"),
    )


class Session(Base):
    """Modelo para sessões de ataque."""

    __tablename__ = "sessions"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid4()))
    device_id = Column(String(36), ForeignKey("devices.id"), nullable=False)
    session_token = Column(String(255), unique=True, nullable=False, index=True)
    started_at = Column(DateTime, default=datetime.utcnow)
    ended_at = Column(DateTime)
    is_active = Column(Boolean, default=True)
    total_screenshots = Column(Integer, default=0)
    last_activity = Column(DateTime, default=datetime.utcnow)

    # Relacionamentos
    device = relationship("Device", back_populates="sessions")

    # Índices
    __table_args__ = (
        Index("idx_session_token", "session_token"),
        Index("idx_session_active", "is_active"),
        Index("idx_session_device", "device_id"),
    )


class AttackLog(Base):
    """Modelo para logs de ataque."""

    __tablename__ = "attack_logs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid4()))
    device_id = Column(String(36), ForeignKey("devices.id"), nullable=True)
    session_id = Column(String(36), ForeignKey("sessions.id"), nullable=True)
    level = Column(
        String(20), nullable=False, index=True
    )  # INFO, WARNING, ERROR, CRITICAL
    message = Column(Text, nullable=False)
    details = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    ip_address = Column(String(45))
    user_agent = Column(Text)

    # Índices
    __table_args__ = (
        Index("idx_log_level", "level"),
        Index("idx_log_timestamp", "timestamp"),
        Index("idx_log_device", "device_id"),
    )


def get_db() -> SQLAlchemySession:
    """Dependency para obter sessão do banco de dados."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_database() -> None:
    """Inicializa o banco de dados criando todas as tabelas."""
    Base.metadata.create_all(bind=engine)


def drop_database() -> None:
    """Remove todas as tabelas do banco de dados."""
    Base.metadata.drop_all(bind=engine)


class DatabaseManager:
    """Gerenciador de operações do banco de dados."""

    def __init__(self):
        self.engine = engine
        self.SessionLocal = SessionLocal

    def create_device(self, device_id: str, ip_address: str, **kwargs) -> Device:
        """Cria um novo dispositivo no banco."""
        with self.SessionLocal() as session:
            device = Device(device_id=device_id, ip_address=ip_address, **kwargs)
            session.add(device)
            session.commit()
            session.refresh(device)
            return device

    def get_device(self, device_id: str) -> Device | None:
        """Obtém um dispositivo pelo ID."""
        with self.SessionLocal() as session:
            return session.query(Device).filter(Device.device_id == device_id).first()

    def get_active_devices(self) -> list[Device]:
        """Obtém todos os dispositivos ativos."""
        with self.SessionLocal() as session:
            return session.query(Device).filter(Device.is_active).all()

    def create_screenshot(
        self, device_id: str, filename: str, file_path: str, **kwargs
    ) -> Screenshot:
        """Cria um novo registro de screenshot."""
        with self.SessionLocal() as session:
            device = session.query(Device).filter(Device.device_id == device_id).first()
            if not device:
                raise ValueError(f"Device {device_id} not found")

            screenshot = Screenshot(
                device_id=device.id, filename=filename, file_path=file_path, **kwargs
            )
            session.add(screenshot)
            session.commit()
            session.refresh(screenshot)
            return screenshot

    def create_session(self, device_id: str, session_token: str) -> Session:
        """Cria uma nova sessão de ataque."""
        with self.SessionLocal() as session:
            device = session.query(Device).filter(Device.device_id == device_id).first()
            if not device:
                raise ValueError(f"Device {device_id} not found")

            attack_session = Session(device_id=device.id, session_token=session_token)
            session.add(attack_session)
            session.commit()
            session.refresh(attack_session)
            return attack_session

    def log_attack_event(self, level: str, message: str, **kwargs) -> AttackLog:
        """Registra um evento de ataque no log."""
        with self.SessionLocal() as session:
            log_entry = AttackLog(level=level, message=message, **kwargs)
            session.add(log_entry)
            session.commit()
            session.refresh(log_entry)
            return log_entry

    def get_recent_screenshots(self, limit: int = 10) -> list[Screenshot]:
        """Obtém screenshots recentes."""
        with self.SessionLocal() as session:
            return (
                session.query(Screenshot)
                .order_by(Screenshot.captured_at.desc())
                .limit(limit)
                .all()
            )

    def get_device_screenshots(
        self, device_id: str, limit: int = 50
    ) -> list[Screenshot]:
        """Obtém screenshots de um dispositivo específico."""
        with self.SessionLocal() as session:
            device = session.query(Device).filter(Device.device_id == device_id).first()
            if not device:
                return []

            return (
                session.query(Screenshot)
                .filter(Screenshot.device_id == device.id)
                .order_by(Screenshot.captured_at.desc())
                .limit(limit)
                .all()
            )


# Instância global do gerenciador
db_manager = DatabaseManager()
