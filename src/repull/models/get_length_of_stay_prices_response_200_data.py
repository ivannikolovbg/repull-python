from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_length_of_stay_prices_response_200_data_source import GetLengthOfStayPricesResponse200DataSource
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_length_of_stay_prices_response_200_data_sends_item import GetLengthOfStayPricesResponse200DataSendsItem





T = TypeVar("T", bound="GetLengthOfStayPricesResponse200Data")



@_attrs_define
class GetLengthOfStayPricesResponse200Data:
    """ 
        Attributes:
            listing_id (str | Unset):
            source (GetLengthOfStayPricesResponse200DataSource | Unset): Always `repull_copy`: what Repull sent, not what
                the channel holds.
            note (str | Unset):
            last_sent_at (datetime.datetime | None | Unset): When the newest send went out; `null` when nothing was sent.
            sends (list[GetLengthOfStayPricesResponse200DataSendsItem] | Unset): Newest first, up to 20.
     """

    listing_id: str | Unset = UNSET
    source: GetLengthOfStayPricesResponse200DataSource | Unset = UNSET
    note: str | Unset = UNSET
    last_sent_at: datetime.datetime | None | Unset = UNSET
    sends: list[GetLengthOfStayPricesResponse200DataSendsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_length_of_stay_prices_response_200_data_sends_item import GetLengthOfStayPricesResponse200DataSendsItem
        listing_id = self.listing_id

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value


        note = self.note

        last_sent_at: None | str | Unset
        if isinstance(self.last_sent_at, Unset):
            last_sent_at = UNSET
        elif isinstance(self.last_sent_at, datetime.datetime):
            last_sent_at = self.last_sent_at.isoformat()
        else:
            last_sent_at = self.last_sent_at

        sends: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sends, Unset):
            sends = []
            for sends_item_data in self.sends:
                sends_item = sends_item_data.to_dict()
                sends.append(sends_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if source is not UNSET:
            field_dict["source"] = source
        if note is not UNSET:
            field_dict["note"] = note
        if last_sent_at is not UNSET:
            field_dict["lastSentAt"] = last_sent_at
        if sends is not UNSET:
            field_dict["sends"] = sends

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_length_of_stay_prices_response_200_data_sends_item import GetLengthOfStayPricesResponse200DataSendsItem
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        _source = d.pop("source", UNSET)
        source: GetLengthOfStayPricesResponse200DataSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = GetLengthOfStayPricesResponse200DataSource(_source)




        note = d.pop("note", UNSET)

        def _parse_last_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sent_at_type_0 = isoparse(data)



                return last_sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_sent_at = _parse_last_sent_at(d.pop("lastSentAt", UNSET))


        _sends = d.pop("sends", UNSET)
        sends: list[GetLengthOfStayPricesResponse200DataSendsItem] | Unset = UNSET
        if _sends is not UNSET:
            sends = []
            for sends_item_data in _sends:
                sends_item = GetLengthOfStayPricesResponse200DataSendsItem.from_dict(sends_item_data)



                sends.append(sends_item)


        get_length_of_stay_prices_response_200_data = cls(
            listing_id=listing_id,
            source=source,
            note=note,
            last_sent_at=last_sent_at,
            sends=sends,
        )


        get_length_of_stay_prices_response_200_data.additional_properties = d
        return get_length_of_stay_prices_response_200_data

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
