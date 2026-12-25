from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PublishPhotoSync")



@_attrs_define
class PublishPhotoSync:
    """ What the publish did to the channel's photos. Present only when the publish pushed photos.

    The channel is brought in line with the listing's own photos (`PUT /v1/listings/{id}/content`): new photos are
    uploaded, photos the listing no longer has are deleted, and the listing's order is applied with its cover first (the
    cover is the listing's thumbnail, else its first photo).

    **Deletion rule:** only photos Repull put on the channel, or matched to one of the listing's photos in a publish,
    are ever deleted. A photo the host added directly on the channel and that matches no listing photo is never deleted
    — it stays, after the listing's photos (`keptChannelPhotos`). Nothing is deleted when the listing has no photos, or
    when an upload of the same publish failed.

        Attributes:
            uploaded (int): Listing photos uploaded in this publish.
            deleted (list[str]): Channel photo ids deleted because the listing no longer has them.
            reordered (bool): True when the channel's photo order was changed to follow the listing's.
            cover_photo_id (None | str): The channel photo that is now the cover (Airbnb: the first photo; Booking.com: the
                property's main photo), when it was set or already right.
            pending (int): Booking.com only: uploaded photos Booking.com is still processing. They get their position and,
                for the cover, the main-photo slot on the next publish.
            kept_channel_photos (int): Photos on the channel that match no listing photo (the host added them there). Left
                alone.
            failures (list[str]): Every photo step that did not land, in words. Non-empty means `errors` has a `photos`
                entry and `published` is false.
            skipped (list[str]): Photo steps deliberately not taken, and why — e.g. a Booking.com property shared with other
                listings keeps its own main photo and gallery order.
            updated (int | Unset): Photos already on the channel whose room (Airbnb), tags (Booking.com) or caption (Airbnb)
                were changed in place to follow the listing — not uploaded again. A photo's room or tags a channel cannot take
                are listed in the publish result's `warnings`.
     """

    uploaded: int
    deleted: list[str]
    reordered: bool
    cover_photo_id: None | str
    pending: int
    kept_channel_photos: int
    failures: list[str]
    skipped: list[str]
    updated: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        uploaded = self.uploaded

        deleted = self.deleted



        reordered = self.reordered

        cover_photo_id: None | str
        cover_photo_id = self.cover_photo_id

        pending = self.pending

        kept_channel_photos = self.kept_channel_photos

        failures = self.failures



        skipped = self.skipped



        updated = self.updated


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "uploaded": uploaded,
            "deleted": deleted,
            "reordered": reordered,
            "coverPhotoId": cover_photo_id,
            "pending": pending,
            "keptChannelPhotos": kept_channel_photos,
            "failures": failures,
            "skipped": skipped,
        })
        if updated is not UNSET:
            field_dict["updated"] = updated

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uploaded = d.pop("uploaded")

        deleted = cast(list[str], d.pop("deleted"))


        reordered = d.pop("reordered")

        def _parse_cover_photo_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cover_photo_id = _parse_cover_photo_id(d.pop("coverPhotoId"))


        pending = d.pop("pending")

        kept_channel_photos = d.pop("keptChannelPhotos")

        failures = cast(list[str], d.pop("failures"))


        skipped = cast(list[str], d.pop("skipped"))


        updated = d.pop("updated", UNSET)

        publish_photo_sync = cls(
            uploaded=uploaded,
            deleted=deleted,
            reordered=reordered,
            cover_photo_id=cover_photo_id,
            pending=pending,
            kept_channel_photos=kept_channel_photos,
            failures=failures,
            skipped=skipped,
            updated=updated,
        )


        publish_photo_sync.additional_properties = d
        return publish_photo_sync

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
