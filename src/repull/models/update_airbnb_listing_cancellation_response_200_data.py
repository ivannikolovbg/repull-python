from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_listing_cancellation_response_200_data_applied_to import UpdateAirbnbListingCancellationResponse200DataAppliedTo
  from ..models.update_airbnb_listing_cancellation_response_200_data_cancellation import UpdateAirbnbListingCancellationResponse200DataCancellation





T = TypeVar("T", bound="UpdateAirbnbListingCancellationResponse200Data")



@_attrs_define
class UpdateAirbnbListingCancellationResponse200Data:
    """ 
        Attributes:
            applied (list[str] | Unset):
            applied_to (UpdateAirbnbListingCancellationResponse200DataAppliedTo | Unset): Which of the fields you sent were
                written to the Airbnb property — they now apply to every room of it — and which to this listing only. `property`
                is `[]` for a listing that is not grouped into a property.
            airbnb_property_id (None | str | Unset): The Airbnb property this listing is grouped into (B&B and serviced-
                apartment listings sharing a host and an address), else `null`. Example: 900001.
            cancellation (UpdateAirbnbListingCancellationResponse200DataCancellation | Unset):
     """

    applied: list[str] | Unset = UNSET
    applied_to: UpdateAirbnbListingCancellationResponse200DataAppliedTo | Unset = UNSET
    airbnb_property_id: None | str | Unset = UNSET
    cancellation: UpdateAirbnbListingCancellationResponse200DataCancellation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_listing_cancellation_response_200_data_applied_to import UpdateAirbnbListingCancellationResponse200DataAppliedTo
        from ..models.update_airbnb_listing_cancellation_response_200_data_cancellation import UpdateAirbnbListingCancellationResponse200DataCancellation
        applied: list[str] | Unset = UNSET
        if not isinstance(self.applied, Unset):
            applied = self.applied



        applied_to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.applied_to, Unset):
            applied_to = self.applied_to.to_dict()

        airbnb_property_id: None | str | Unset
        if isinstance(self.airbnb_property_id, Unset):
            airbnb_property_id = UNSET
        else:
            airbnb_property_id = self.airbnb_property_id

        cancellation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cancellation, Unset):
            cancellation = self.cancellation.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if applied is not UNSET:
            field_dict["applied"] = applied
        if applied_to is not UNSET:
            field_dict["appliedTo"] = applied_to
        if airbnb_property_id is not UNSET:
            field_dict["airbnbPropertyId"] = airbnb_property_id
        if cancellation is not UNSET:
            field_dict["cancellation"] = cancellation

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_listing_cancellation_response_200_data_applied_to import UpdateAirbnbListingCancellationResponse200DataAppliedTo
        from ..models.update_airbnb_listing_cancellation_response_200_data_cancellation import UpdateAirbnbListingCancellationResponse200DataCancellation
        d = dict(src_dict)
        applied = cast(list[str], d.pop("applied", UNSET))


        _applied_to = d.pop("appliedTo", UNSET)
        applied_to: UpdateAirbnbListingCancellationResponse200DataAppliedTo | Unset
        if isinstance(_applied_to,  Unset):
            applied_to = UNSET
        else:
            applied_to = UpdateAirbnbListingCancellationResponse200DataAppliedTo.from_dict(_applied_to)




        def _parse_airbnb_property_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        airbnb_property_id = _parse_airbnb_property_id(d.pop("airbnbPropertyId", UNSET))


        _cancellation = d.pop("cancellation", UNSET)
        cancellation: UpdateAirbnbListingCancellationResponse200DataCancellation | Unset
        if isinstance(_cancellation,  Unset):
            cancellation = UNSET
        else:
            cancellation = UpdateAirbnbListingCancellationResponse200DataCancellation.from_dict(_cancellation)




        update_airbnb_listing_cancellation_response_200_data = cls(
            applied=applied,
            applied_to=applied_to,
            airbnb_property_id=airbnb_property_id,
            cancellation=cancellation,
        )


        update_airbnb_listing_cancellation_response_200_data.additional_properties = d
        return update_airbnb_listing_cancellation_response_200_data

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
