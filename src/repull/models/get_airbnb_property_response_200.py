from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_airbnb_property_response_200_status_type_1 import GetAirbnbPropertyResponse200StatusType1
from ..models.get_airbnb_property_response_200_status_type_2_type_1 import GetAirbnbPropertyResponse200StatusType2Type1
from ..models.get_airbnb_property_response_200_status_type_3_type_1 import GetAirbnbPropertyResponse200StatusType3Type1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_airbnb_property_response_200_attributes import GetAirbnbPropertyResponse200Attributes
  from ..models.get_airbnb_property_response_200_descriptions import GetAirbnbPropertyResponse200Descriptions
  from ..models.get_airbnb_property_response_200_rooms_item import GetAirbnbPropertyResponse200RoomsItem
  from ..models.get_airbnb_property_response_200_spaces_item import GetAirbnbPropertyResponse200SpacesItem
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetAirbnbPropertyResponse200")



@_attrs_define
class GetAirbnbPropertyResponse200:
    """ 
        Attributes:
            property_id (str | Unset):  Example: 1516536547027629608.
            hotel_id (str | Unset):  Example: airbnb:1516536547027629608.
            host_id (str | Unset):  Example: 22756813.
            type_ (None | str | Unset):  Example: BNB.
            status (GetAirbnbPropertyResponse200StatusType1 | GetAirbnbPropertyResponse200StatusType2Type1 |
                GetAirbnbPropertyResponse200StatusType3Type1 | None | Unset): `in_progress` until activated (not visible to
                guests); `published` once a room is published.
            name (None | str | Unset):
            cover_photo_url (None | str | Unset):
            unit_limit (int | Unset): Rooms Airbnb allows: 30, or 5 for a B&B in France. Example: 30.
            units_used (int | Unset): Rooms in the property now (Airbnb's live count). Example: 3.
            rooms (list[GetAirbnbPropertyResponse200RoomsItem] | Unset):
            attributes (GetAirbnbPropertyResponse200Attributes | Unset): The settings every room of the property shares.
            descriptions (GetAirbnbPropertyResponse200Descriptions | Unset): The property's shared texts (one copy, not per
                language). A room's own name, summary, space, access, interaction and notes override them for that room.
            spaces (list[GetAirbnbPropertyResponse200SpacesItem] | Unset):
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    property_id: str | Unset = UNSET
    hotel_id: str | Unset = UNSET
    host_id: str | Unset = UNSET
    type_: None | str | Unset = UNSET
    status: GetAirbnbPropertyResponse200StatusType1 | GetAirbnbPropertyResponse200StatusType2Type1 | GetAirbnbPropertyResponse200StatusType3Type1 | None | Unset = UNSET
    name: None | str | Unset = UNSET
    cover_photo_url: None | str | Unset = UNSET
    unit_limit: int | Unset = UNSET
    units_used: int | Unset = UNSET
    rooms: list[GetAirbnbPropertyResponse200RoomsItem] | Unset = UNSET
    attributes: GetAirbnbPropertyResponse200Attributes | Unset = UNSET
    descriptions: GetAirbnbPropertyResponse200Descriptions | Unset = UNSET
    spaces: list[GetAirbnbPropertyResponse200SpacesItem] | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_airbnb_property_response_200_attributes import GetAirbnbPropertyResponse200Attributes
        from ..models.get_airbnb_property_response_200_descriptions import GetAirbnbPropertyResponse200Descriptions
        from ..models.get_airbnb_property_response_200_rooms_item import GetAirbnbPropertyResponse200RoomsItem
        from ..models.get_airbnb_property_response_200_spaces_item import GetAirbnbPropertyResponse200SpacesItem
        from ..models.import_notice import ImportNotice
        property_id = self.property_id

        hotel_id = self.hotel_id

        host_id = self.host_id

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, GetAirbnbPropertyResponse200StatusType1):
            status = self.status.value
        elif isinstance(self.status, GetAirbnbPropertyResponse200StatusType2Type1):
            status = self.status.value
        elif isinstance(self.status, GetAirbnbPropertyResponse200StatusType3Type1):
            status = self.status.value
        else:
            status = self.status

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        cover_photo_url: None | str | Unset
        if isinstance(self.cover_photo_url, Unset):
            cover_photo_url = UNSET
        else:
            cover_photo_url = self.cover_photo_url

        unit_limit = self.unit_limit

        units_used = self.units_used

        rooms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rooms, Unset):
            rooms = []
            for rooms_item_data in self.rooms:
                rooms_item = rooms_item_data.to_dict()
                rooms.append(rooms_item)



        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        descriptions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.descriptions, Unset):
            descriptions = self.descriptions.to_dict()

        spaces: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.spaces, Unset):
            spaces = []
            for spaces_item_data in self.spaces:
                spaces_item = spaces_item_data.to_dict()
                spaces.append(spaces_item)



        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if host_id is not UNSET:
            field_dict["hostId"] = host_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if name is not UNSET:
            field_dict["name"] = name
        if cover_photo_url is not UNSET:
            field_dict["coverPhotoUrl"] = cover_photo_url
        if unit_limit is not UNSET:
            field_dict["unitLimit"] = unit_limit
        if units_used is not UNSET:
            field_dict["unitsUsed"] = units_used
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if descriptions is not UNSET:
            field_dict["descriptions"] = descriptions
        if spaces is not UNSET:
            field_dict["spaces"] = spaces
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_airbnb_property_response_200_attributes import GetAirbnbPropertyResponse200Attributes
        from ..models.get_airbnb_property_response_200_descriptions import GetAirbnbPropertyResponse200Descriptions
        from ..models.get_airbnb_property_response_200_rooms_item import GetAirbnbPropertyResponse200RoomsItem
        from ..models.get_airbnb_property_response_200_spaces_item import GetAirbnbPropertyResponse200SpacesItem
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        hotel_id = d.pop("hotelId", UNSET)

        host_id = d.pop("hostId", UNSET)

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_status(data: object) -> GetAirbnbPropertyResponse200StatusType1 | GetAirbnbPropertyResponse200StatusType2Type1 | GetAirbnbPropertyResponse200StatusType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = GetAirbnbPropertyResponse200StatusType1(data)



                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_2_type_1 = GetAirbnbPropertyResponse200StatusType2Type1(data)



                return status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_3_type_1 = GetAirbnbPropertyResponse200StatusType3Type1(data)



                return status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetAirbnbPropertyResponse200StatusType1 | GetAirbnbPropertyResponse200StatusType2Type1 | GetAirbnbPropertyResponse200StatusType3Type1 | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_cover_photo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cover_photo_url = _parse_cover_photo_url(d.pop("coverPhotoUrl", UNSET))


        unit_limit = d.pop("unitLimit", UNSET)

        units_used = d.pop("unitsUsed", UNSET)

        _rooms = d.pop("rooms", UNSET)
        rooms: list[GetAirbnbPropertyResponse200RoomsItem] | Unset = UNSET
        if _rooms is not UNSET:
            rooms = []
            for rooms_item_data in _rooms:
                rooms_item = GetAirbnbPropertyResponse200RoomsItem.from_dict(rooms_item_data)



                rooms.append(rooms_item)


        _attributes = d.pop("attributes", UNSET)
        attributes: GetAirbnbPropertyResponse200Attributes | Unset
        if isinstance(_attributes,  Unset):
            attributes = UNSET
        else:
            attributes = GetAirbnbPropertyResponse200Attributes.from_dict(_attributes)




        _descriptions = d.pop("descriptions", UNSET)
        descriptions: GetAirbnbPropertyResponse200Descriptions | Unset
        if isinstance(_descriptions,  Unset):
            descriptions = UNSET
        else:
            descriptions = GetAirbnbPropertyResponse200Descriptions.from_dict(_descriptions)




        _spaces = d.pop("spaces", UNSET)
        spaces: list[GetAirbnbPropertyResponse200SpacesItem] | Unset = UNSET
        if _spaces is not UNSET:
            spaces = []
            for spaces_item_data in _spaces:
                spaces_item = GetAirbnbPropertyResponse200SpacesItem.from_dict(spaces_item_data)



                spaces.append(spaces_item)


        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_airbnb_property_response_200 = cls(
            property_id=property_id,
            hotel_id=hotel_id,
            host_id=host_id,
            type_=type_,
            status=status,
            name=name,
            cover_photo_url=cover_photo_url,
            unit_limit=unit_limit,
            units_used=units_used,
            rooms=rooms,
            attributes=attributes,
            descriptions=descriptions,
            spaces=spaces,
            import_notice=import_notice,
        )


        get_airbnb_property_response_200.additional_properties = d
        return get_airbnb_property_response_200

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
