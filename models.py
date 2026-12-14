
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
from sqlalchemy import CheckConstraint, ForeignKeyConstraint
from sqlalchemy import Numeric

db = SQLAlchemy()


# 1. USERS TABLE
class User(UserMixin, db.Model):

    __tablename__ = "users"

    user_id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(50), unique=True, nullable=False
    )

    email = db.Column(
        db.String(255), unique=True, nullable=False
    )

    password_hash = db.Column(
        db.String(255), nullable=False
    )

    created_at = db.Column(
        db.DateTime, default=datetime.utcnow, nullable=False
    )

    palettes = db.relationship(
        "Palette", back_populates="user",
        cascade="all, delete-orphan"
    )

    analyses = db.relationship(
        "Analysis", back_populates="user",
        cascade="all, delete-orphan"
    )

    def get_id(self):
        return str(self.user_id)


# 2. PALETTES TABLE
class Palette(db.Model):

    __tablename__ = "palettes"

    palette_id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    palette_name = db.Column(
        db.String(100), nullable=False
    )

    created_at = db.Column(
        db.DateTime, default=datetime.utcnow, nullable=False
    )

    user = db.relationship(
        "User", back_populates="palettes"
    )

    colours = db.relationship(
        "PaletteColour", back_populates="palette",
        cascade="all, delete-orphan"
    )


# 3. COLOURS TABLE
class Colour(db.Model):

    __tablename__ = "colours"

    colour_id = db.Column(db.Integer, primary_key=True)

    colour_name = db.Column(db.String(100), nullable=True)

    red = db.Column(db.Integer, nullable=False)
    green = db.Column(db.Integer, nullable=False)
    blue = db.Column(db.Integer, nullable=False)

    hue = db.Column(Numeric(6, 2), nullable=False)
    saturation = db.Column(Numeric(6, 2), nullable=False)
    lightness = db.Column(Numeric(6, 2), nullable=False)

    cyan = db.Column(Numeric(6, 2), nullable=False)
    magenta = db.Column(Numeric(6, 2), nullable=False)
    yellow = db.Column(Numeric(6, 2), nullable=False)
    black = db.Column(Numeric(6, 2), nullable=False)

    lab_l = db.Column(Numeric(8, 3), nullable=True)
    lab_a = db.Column(Numeric(8, 3), nullable=True)
    lab_b = db.Column(Numeric(8, 3), nullable=True)

    __table_args__ = (
        CheckConstraint("red BETWEEN 0 AND 255"),
        CheckConstraint("green BETWEEN 0 AND 255"),
        CheckConstraint("blue BETWEEN 0 AND 255"),
        CheckConstraint("hue BETWEEN 0 AND 360"),
        CheckConstraint("saturation BETWEEN 0 AND 100"),
        CheckConstraint("lightness BETWEEN 0 AND 100"),
        CheckConstraint("cyan BETWEEN 0 AND 100"),
        CheckConstraint("magenta BETWEEN 0 AND 100"),
        CheckConstraint("yellow BETWEEN 0 AND 100"),
        CheckConstraint("black BETWEEN 0 AND 100"),
        CheckConstraint("lab_l IS NULL OR lab_l BETWEEN 0 AND 100"),
        CheckConstraint("lab_a IS NULL OR lab_a BETWEEN -128 AND 127"),
        CheckConstraint("lab_b IS NULL OR lab_b BETWEEN -128 AND 127")
    )

    palettes = db.relationship(
        "PaletteColour", back_populates="colour"
    )

    analyses = db.relationship(
        "AnalysisColour", back_populates="colour"
    )


# 4. PALETTE_COLOURS TABLE
class PaletteColour(db.Model):

    __tablename__ = "palette_colours"

    palette_id = db.Column(
        db.Integer,
        db.ForeignKey("palettes.palette_id"),
        primary_key=True
    )

    colour_id = db.Column(
        db.Integer,
        db.ForeignKey("colours.colour_id"),
        primary_key=True
    )

    added_at = db.Column(
        db.DateTime, default=datetime.utcnow, nullable=False
    )

    palette = db.relationship(
        "Palette", back_populates="colours"
    )

    colour = db.relationship(
        "Colour", back_populates="palettes"
    )


# 5. ANALYSES TABLE
class Analysis(db.Model):

    __tablename__ = "analyses"

    analysis_id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    analysis_name = db.Column(
        db.String(100), nullable=False
    )

    image_path = db.Column(
        db.String(500), nullable=True
    )

    created_at = db.Column(
        db.DateTime, default=datetime.utcnow, nullable=False
    )

    target_colour_id = db.Column(
        db.Integer,
        db.ForeignKey("colours.colour_id"),
        nullable=True
    )

    recommendation_colour_id = db.Column(
        db.Integer,
        db.ForeignKey("colours.colour_id"),
        nullable=True
    )

    mix_ratio = db.Column(
        db.String(100), nullable=True
    )

    user = db.relationship(
        "User", back_populates="analyses"
    )

    target_colour = db.relationship(
        "Colour", foreign_keys=[target_colour_id]
    )

    recommendation_colour = db.relationship(
        "Colour", foreign_keys=[recommendation_colour_id]
    )

    colours = db.relationship(
        "AnalysisColour", back_populates="analysis",
        cascade="all, delete-orphan"
    )


# 6. ANALYSIS_COLOURS TABLE
class AnalysisColour(db.Model):

    __tablename__ = "analysis_colours"

    analysis_id = db.Column(
        db.Integer,
        db.ForeignKey("analyses.analysis_id"),
        primary_key=True
    )

    colour_id = db.Column(
        db.Integer,
        db.ForeignKey("colours.colour_id"),
        primary_key=True
    )

    percentage = db.Column(
        Numeric(5, 2), nullable=True
    )

    display_order = db.Column(
        db.Integer, nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "percentage IS NULL OR percentage BETWEEN 0 AND 100"
        ),
        CheckConstraint("display_order > 0")
    )

    analysis = db.relationship(
        "Analysis", back_populates="colours"
    )

    colour = db.relationship(
        "Colour", back_populates="analyses"
    )
