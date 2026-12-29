from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.availability_write_result_synced import AvailabilityWriteResultSynced
  from ..models.kept_closed_night import KeptClosedNight
  from ..models.update_expedia_listing_availability_response_200_expedia import UpdateExpediaListingAvailabilityResponse200Expedia





T = TypeVar("T", bound="UpdateExpediaListingAvailabilityResponse200")



@_attrs_define
class UpdateExpediaListingAvailabilityResponse200:
    """ 
        Attributes:
            listing_ids (list[str] | Unset):
            dates (int | Unset): How many dates were written.
            operations (int | Unset): How many operations were applied: the length of `operations[]`, or 1 for a write with
                one value set. Example: 365.
            synced (AvailabilityWriteResultSynced | Unset): Per-channel push outcome, always present. The counts cover only
                the channels the write was sent to. A partial failure is surfaced, not swallowed: "saved locally but the channel
                rejected it" is precisely the state a caller must know about. A channel with sync off is not listed; `attempted:
                0` with an empty `channels` list means the change was saved in Repull but not sent to any channel.
            kept_closed (list[KeptClosedNight] | Unset): Nights this write asked to open but did not apply, because a
                reservation holds them. Nothing in the write changed those nights; every night not listed was applied as asked.
                Empty when every night was applied.
            warning (str | Unset): Present only when something did not go as asked: a night was not applied (see
                `keptClosed`) or a channel push failed (see `synced.channels`).
            expedia (UpdateExpediaListingAvailabilityResponse200Expedia | Unset): The Expedia room type this listing is a
                unit of.
     """

    listing_ids: list[str] | Unset = UNSET
    dates: int | Unset = UNSET
    operations: int | Unset = UNSET
    synced: AvailabilityWriteResultSynced | Unset = UNSET
    kept_closed: list[KeptClosedNight] | Unset = UNSET
    warning: str | Unset = UNSET
    expedia: UpdateExpediaListingAvailabilityResponse200Expedia | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.availability_write_result_synced import AvailabilityWriteResultSynced
        from ..models.kept_closed_night import KeptClosedNight
        from ..models.update_expedia_listing_availability_response_200_expedia import UpdateExpediaListingAvailabilityResponse200Expedia
        listing_ids: list[str] | Unset = UNSET
        if not isinstance(self.listing_ids, Unset):
            listing_ids = self.listing_ids



        dates = self.dates

        operations = self.operations

        synced: dict[str, Any] | Unset = UNSET
        if not isinstance(self.synced, Unset):
            synced = self.synced.to_dict()

        kept_closed: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.kept_closed, Unset):
            kept_closed = []
            for kept_closed_item_data in self.kept_closed:
                kept_closed_item = kept_closed_item_data.to_dict()
                kept_closed.append(kept_closed_item)



        warning = self.warning

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_ids is not UNSET:
            field_dict["listingIds"] = listing_ids
        if dates is not UNSET:
            field_dict["dates"] = dates
        if operations is not UNSET:
            field_dict["operations"] = operations
        if synced is not UNSET:
            field_dict["synced"] = synced
        if kept_closed is not UNSET:
            field_dict["keptClosed"] = kept_closed
        if warning is not UNSET:
            field_dict["warning"] = warning
        if expedia is not UNSET:
            field_dict["expedia"] = expedia

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.availability_write_result_synced import AvailabilityWriteResultSynced
        from ..models.kept_closed_night import KeptClosedNight
        from ..models.update_expedia_listing_availability_response_200_expedia import UpdateExpediaListingAvailabilityResponse200Expedia
        d = dict(src_dict)
        listing_ids = cast(list[str], d.pop("listingIds", UNSET))


        dates = d.pop("dates", UNSET)

        operations = d.pop("operations", UNSET)

        _synced = d.pop("synced", UNSET)
        synced: AvailabilityWriteResultSynced | Unset
        if isinstance(_synced,  Unset):
            synced = UNSET
        else:
            synced = AvailabilityWriteResultSynced.from_dict(_synced)




        _kept_closed = d.pop("keptClosed", UNSET)
        kept_closed: list[KeptClosedNight] | Unset = UNSET
        if _kept_closed is not UNSET:
            kept_closed = []
            for kept_closed_item_data in _kept_closed:
                kept_closed_item = KeptClosedNight.from_dict(kept_closed_item_data)



                kept_closed.append(kept_closed_item)


        warning = d.pop("warning", UNSET)

        _expedia = d.pop("expedia", UNSET)
        expedia: UpdateExpediaListingAvailabilityResponse200Expedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = UpdateExpediaListingAvailabilityResponse200Expedia.from_dict(_expedia)




        update_expedia_listing_availability_response_200 = cls(
            listing_ids=listing_ids,
            dates=dates,
            operations=operations,
            synced=synced,
            kept_closed=kept_closed,
            warning=warning,
            expedia=expedia,
        )


        update_expedia_listing_availability_response_200.additional_properties = d
        return update_expedia_listing_availability_response_200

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
