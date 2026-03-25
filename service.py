from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_transcriptions(request: Request, db: Session):

    query = db.query(models.Transcriptions)

    transcriptions_all = query.all()
    transcriptions_all = (
        [new_data.to_dict() for new_data in transcriptions_all]
        if transcriptions_all
        else transcriptions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_all": transcriptions_all},
    }
    return res


async def get_transcriptions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transcriptions)
    query = query.filter(and_(models.Transcriptions.id == id))

    transcriptions_one = query.first()

    transcriptions_one = (
        (
            transcriptions_one.to_dict()
            if hasattr(transcriptions_one, "to_dict")
            else vars(transcriptions_one)
        )
        if transcriptions_one
        else transcriptions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_one": transcriptions_one},
    }
    return res


async def post_transcriptions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTranscriptions,
):
    user_id: Union[int, float] = raw_data.user_id
    file_name: str = raw_data.file_name
    status: str = raw_data.status
    raw_text: str = raw_data.raw_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "raw_text": raw_text,
        "file_name": file_name,
        "created_at_dt": created_at_dt,
    }
    new_transcriptions = models.Transcriptions(**record_to_be_added)
    db.add(new_transcriptions)
    db.commit()
    # db.refresh(new_transcriptions)
    transcriptions_inserted_record = new_transcriptions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_inserted_record": transcriptions_inserted_record},
    }
    return res


async def put_transcriptions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTranscriptionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    file_name: str = raw_data.file_name
    status: str = raw_data.status
    raw_text: str = raw_data.raw_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transcriptions)
    query = query.filter(and_(models.Transcriptions.id == id))
    transcriptions_edited_record = query.first()

    if transcriptions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "raw_text": raw_text,
            "file_name": file_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(transcriptions_edited_record, key, value)

        db.commit()

        # db.refresh(transcriptions_edited_record)

        transcriptions_edited_record = (
            transcriptions_edited_record.to_dict()
            if hasattr(transcriptions_edited_record, "to_dict")
            else vars(transcriptions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_edited_record": transcriptions_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_speaker_labels(request: Request, db: Session):

    query = db.query(models.SpeakerLabels)

    speaker_labels_all = query.all()
    speaker_labels_all = (
        [new_data.to_dict() for new_data in speaker_labels_all]
        if speaker_labels_all
        else speaker_labels_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"speaker_labels_all": speaker_labels_all},
    }
    return res


async def get_speaker_labels_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.SpeakerLabels)
    query = query.filter(and_(models.SpeakerLabels.id == id))

    speaker_labels_one = query.first()

    speaker_labels_one = (
        (
            speaker_labels_one.to_dict()
            if hasattr(speaker_labels_one, "to_dict")
            else vars(speaker_labels_one)
        )
        if speaker_labels_one
        else speaker_labels_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"speaker_labels_one": speaker_labels_one},
    }
    return res


async def post_speaker_labels(
    request: Request,
    db: Session,
    raw_data: schemas.PostSpeakerLabels,
):
    transcription_id: Union[int, float] = raw_data.transcription_id
    label_name: str = raw_data.label_name
    internal_id: str = raw_data.internal_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "label_name": label_name,
        "internal_id": internal_id,
        "created_at_dt": created_at_dt,
        "transcription_id": transcription_id,
    }
    new_speaker_labels = models.SpeakerLabels(**record_to_be_added)
    db.add(new_speaker_labels)
    db.commit()
    # db.refresh(new_speaker_labels)
    speaker_labels_inserted_record = new_speaker_labels.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"speaker_labels_inserted_record": speaker_labels_inserted_record},
    }
    return res


async def put_speaker_labels_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSpeakerLabelsId,
):
    id: Union[int, float] = raw_data.id
    transcription_id: Union[int, float] = raw_data.transcription_id
    label_name: str = raw_data.label_name
    internal_id: str = raw_data.internal_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SpeakerLabels)
    query = query.filter(and_(models.SpeakerLabels.id == id))
    speaker_labels_edited_record = query.first()

    if speaker_labels_edited_record:
        for key, value in {
            "id": id,
            "label_name": label_name,
            "internal_id": internal_id,
            "created_at_dt": created_at_dt,
            "transcription_id": transcription_id,
        }.items():
            setattr(speaker_labels_edited_record, key, value)

        db.commit()

        # db.refresh(speaker_labels_edited_record)

        speaker_labels_edited_record = (
            speaker_labels_edited_record.to_dict()
            if hasattr(speaker_labels_edited_record, "to_dict")
            else vars(speaker_labels_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"speaker_labels_edited_record": speaker_labels_edited_record},
    }
    return res


async def delete_speaker_labels_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.SpeakerLabels)
    query = query.filter(and_(models.SpeakerLabels.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        speaker_labels_deleted = record_to_delete.to_dict()
    else:
        speaker_labels_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"speaker_labels_deleted": speaker_labels_deleted},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    is_guest: Union[int, float] = raw_data.is_guest
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "is_guest": is_guest,
        "created_at_dt": created_at_dt,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    is_guest: Union[int, float] = raw_data.is_guest
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_guest": is_guest,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def delete_transcriptions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.Transcriptions)
    query = query.filter(and_(models.Transcriptions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transcriptions_deleted = record_to_delete.to_dict()
    else:
        transcriptions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_deleted": transcriptions_deleted},
    }
    return res
