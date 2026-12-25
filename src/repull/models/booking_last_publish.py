from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.booking_publish_result_skipped_item import BookingPublishResultSkippedItem
  from ..models.booking_publish_section_error import BookingPublishSectionError
  from ..models.publish_photo_sync import PublishPhotoSync





T = TypeVar("T", bound="BookingLastPublish")



@_attrs_define
class BookingLastPublish:
    """ The last Booking.com publish, section by section: what landed (`sections`), what failed and Booking.com's reason
    (`errors`), what was left alone and why (`skipped`), plus photos and warnings — the same shape the publish call
    returns.

        Attributes:
            published (bool): True only when EVERY attempted section reached Booking.com.
            sections (list[str]): Sections that landed on Booking.com. Example: ['details', 'description', 'photos'].
            errors (list[BookingPublishSectionError]): Per-section failures. Empty when `published` is true.
            reason (str | Unset): Set when the publish never started at all — most often because the listing is not mapped
                to any Booking.com property yet. Finish the Connect flow (`POST /v1/connect/booking/map-rooms`) and publish
                again.
            hotel_id (None | str | Unset): The Booking.com property this publish wrote into — resolved from the listing's
                mapping, or the one you named. Always read it back: a listing can be mapped to several properties, and this
                states which one actually received the content. Null when the listing is mapped to no property, in which case
                nothing was pushed.
            warnings (list[str] | Unset): Steps that did not fail the publish but need your attention — e.g. photos
                Booking.com is still processing: their position and the main photo follow on the next publish.
            photos (PublishPhotoSync | Unset): What the publish did to the channel's photos. Present only when the publish
                pushed photos.

                The channel is brought in line with the listing's own photos (`PUT /v1/listings/{id}/content`): new photos are
                uploaded, photos the listing no longer has are deleted, and the listing's order is applied with its cover first
                (the cover is the listing's thumbnail, else its first photo).

                **Deletion rule:** only photos Repull put on the channel, or matched to one of the listing's photos in a
                publish, are ever deleted. A photo the host added directly on the channel and that matches no listing photo is
                never deleted — it stays, after the listing's photos (`keptChannelPhotos`). Nothing is deleted when the listing
                has no photos, or when an upload of the same publish failed.
            skipped (list[BookingPublishResultSkippedItem] | Unset): Sections the publish deliberately left as Booking.com
                has them, with the reason — neither landed nor failed. E.g. a property description the host set in the Extranet,
                kept because the listing's description was not changed since the last publish; the facilities Booking.com holds,
                kept because the listing's amenities were not changed; a derived rate plan's cancellation policy. Change the
                content through `PUT /v1/listings/{id}/content` and publish again to send it. Empty when nothing was left alone.
            publish_id (None | str | Unset): The publish this result belongs to — the `publishId` the publish call returned.
            started_at (datetime.datetime | None | Unset):
            finished_at (datetime.datetime | None | Unset):
     """

    published: bool
    sections: list[str]
    errors: list[BookingPublishSectionError]
    reason: str | Unset = UNSET
    hotel_id: None | str | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    photos: PublishPhotoSync | Unset = UNSET
    skipped: list[BookingPublishResultSkippedItem] | Unset = UNSET
    publish_id: None | str | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    finished_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_publish_result_skipped_item import BookingPublishResultSkippedItem
        from ..models.booking_publish_section_error import BookingPublishSectionError
        from ..models.publish_photo_sync import PublishPhotoSync
        published = self.published

        sections = self.sections



        errors = []
        for errors_item_data in self.errors:
            errors_item = errors_item_data.to_dict()
            errors.append(errors_item)



        reason = self.reason

        hotel_id: None | str | Unset
        if isinstance(self.hotel_id, Unset):
            hotel_id = UNSET
        else:
            hotel_id = self.hotel_id

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings



        photos: dict[str, Any] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = self.photos.to_dict()

        skipped: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skipped, Unset):
            skipped = []
            for skipped_item_data in self.skipped:
                skipped_item = skipped_item_data.to_dict()
                skipped.append(skipped_item)



        publish_id: None | str | Unset
        if isinstance(self.publish_id, Unset):
            publish_id = UNSET
        else:
            publish_id = self.publish_id

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        elif isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "published": published,
            "sections": sections,
            "errors": errors,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if photos is not UNSET:
            field_dict["photos"] = photos
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if publish_id is not UNSET:
            field_dict["publishId"] = publish_id
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_publish_result_skipped_item import BookingPublishResultSkippedItem
        from ..models.booking_publish_section_error import BookingPublishSectionError
        from ..models.publish_photo_sync import PublishPhotoSync
        d = dict(src_dict)
        published = d.pop("published")

        sections = cast(list[str], d.pop("sections"))


        errors = []
        _errors = d.pop("errors")
        for errors_item_data in (_errors):
            errors_item = BookingPublishSectionError.from_dict(errors_item_data)



            errors.append(errors_item)


        reason = d.pop("reason", UNSET)

        def _parse_hotel_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hotel_id = _parse_hotel_id(d.pop("hotelId", UNSET))


        warnings = cast(list[str], d.pop("warnings", UNSET))


        _photos = d.pop("photos", UNSET)
        photos: PublishPhotoSync | Unset
        if isinstance(_photos,  Unset):
            photos = UNSET
        else:
            photos = PublishPhotoSync.from_dict(_photos)




        _skipped = d.pop("skipped", UNSET)
        skipped: list[BookingPublishResultSkippedItem] | Unset = UNSET
        if _skipped is not UNSET:
            skipped = []
            for skipped_item_data in _skipped:
                skipped_item = BookingPublishResultSkippedItem.from_dict(skipped_item_data)



                skipped.append(skipped_item)


        def _parse_publish_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        publish_id = _parse_publish_id(d.pop("publishId", UNSET))


        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = isoparse(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))


        def _parse_finished_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = isoparse(data)



                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        finished_at = _parse_finished_at(d.pop("finishedAt", UNSET))


        booking_last_publish = cls(
            published=published,
            sections=sections,
            errors=errors,
            reason=reason,
            hotel_id=hotel_id,
            warnings=warnings,
            photos=photos,
            skipped=skipped,
            publish_id=publish_id,
            started_at=started_at,
            finished_at=finished_at,
        )


        booking_last_publish.additional_properties = d
        return booking_last_publish

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
