from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_connection import AirbnbConnection
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetAirbnbListingResponse200")



@_attrs_define
class GetAirbnbListingResponse200:
    """ 
        Attributes:
            listing_id (str | Unset): Repull listing id Example: 6248.
            name (str | Unset): The host's internal nickname for the listing. Example: Oceanview Villa.
            public_name (None | str | Unset): The title guests see on the channel (e.g. the Airbnb listing title). `name` is
                the host's internal nickname for the listing; show `publicName` in anything a guest or end user reads. Present
                on inactive rows too. Example: Centre Oxford bright single room D.
            city (None | str | Unset):  Example: Malibu.
            thumbnail_url (None | str | Unset): Cover photo URL for the listing. **Only present when the caller passes
                `?include=thumbnail`.** `null` when the listing has no cover photo stored — the listing is still returned.
            connections (list[AirbnbConnection] | Unset):
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    listing_id: str | Unset = UNSET
    name: str | Unset = UNSET
    public_name: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    thumbnail_url: None | str | Unset = UNSET
    connections: list[AirbnbConnection] | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_connection import AirbnbConnection
        from ..models.import_notice import ImportNotice
        listing_id = self.listing_id

        name = self.name

        public_name: None | str | Unset
        if isinstance(self.public_name, Unset):
            public_name = UNSET
        else:
            public_name = self.public_name

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url

        connections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = []
            for connections_item_data in self.connections:
                connections_item = connections_item_data.to_dict()
                connections.append(connections_item)



        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if name is not UNSET:
            field_dict["name"] = name
        if public_name is not UNSET:
            field_dict["publicName"] = public_name
        if city is not UNSET:
            field_dict["city"] = city
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url
        if connections is not UNSET:
            field_dict["connections"] = connections
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_connection import AirbnbConnection
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        name = d.pop("name", UNSET)

        def _parse_public_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        public_name = _parse_public_name(d.pop("publicName", UNSET))


        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))


        _connections = d.pop("connections", UNSET)
        connections: list[AirbnbConnection] | Unset = UNSET
        if _connections is not UNSET:
            connections = []
            for connections_item_data in _connections:
                connections_item = AirbnbConnection.from_dict(connections_item_data)



                connections.append(connections_item)


        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_airbnb_listing_response_200 = cls(
            listing_id=listing_id,
            name=name,
            public_name=public_name,
            city=city,
            thumbnail_url=thumbnail_url,
            connections=connections,
            import_notice=import_notice,
        )


        get_airbnb_listing_response_200.additional_properties = d
        return get_airbnb_listing_response_200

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
