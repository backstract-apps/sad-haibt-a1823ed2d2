from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    is_guest: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    is_guest: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transcriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    file_name: Optional[str]=None
    status: Optional[str]=None
    raw_text: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTranscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    file_name: Optional[str]=None
    status: Optional[str]=None
    raw_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SpeakerLabels(BaseModel):
    transcription_id: Optional[Union[int, float]]=None
    label_name: Optional[str]=None
    internal_id: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSpeakerLabels(BaseModel):
    transcription_id: Optional[Union[int, float]]=None
    label_name: Optional[str]=None
    internal_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTranscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    file_name: Optional[str]=None
    status: Optional[str]=None
    raw_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTranscriptionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    file_name: Optional[str]=None
    status: Optional[str]=None
    raw_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSpeakerLabels(BaseModel):
    transcription_id: Optional[Union[int, float]]=None
    label_name: Optional[str]=None
    internal_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSpeakerLabelsId(BaseModel):
    id: Union[int, float] = Field(...)
    transcription_id: Optional[Union[int, float]]=None
    label_name: Optional[str]=None
    internal_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    is_guest: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    is_guest: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTranscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transcriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSpeakerLabelsIdQueryParams(BaseModel):
    """Query parameter validation for get_speaker_labels_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSpeakerLabelsIdQueryParams(BaseModel):
    """Query parameter validation for delete_speaker_labels_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTranscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transcriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
