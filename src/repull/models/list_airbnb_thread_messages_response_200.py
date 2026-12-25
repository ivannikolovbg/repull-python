from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.import_notice import ImportNotice
  from ..models.list_airbnb_thread_messages_response_200_data_freshness import ListAirbnbThreadMessagesResponse200DataFreshness
  from ..models.list_airbnb_thread_messages_response_200_data_item import ListAirbnbThreadMessagesResponse200DataItem
  from ..models.list_airbnb_thread_messages_response_200_pagination import ListAirbnbThreadMessagesResponse200Pagination





T = TypeVar("T", bound="ListAirbnbThreadMessagesResponse200")



@_attrs_define
class ListAirbnbThreadMessagesResponse200:
    """ 
        Attributes:
            data (list[ListAirbnbThreadMessagesResponse200DataItem] | Unset):
            pagination (ListAirbnbThreadMessagesResponse200Pagination | Unset): Absent when `?all=true`.
            data_freshness (ListAirbnbThreadMessagesResponse200DataFreshness | Unset): When this workspace's Airbnb data was
                last synced.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    data: list[ListAirbnbThreadMessagesResponse200DataItem] | Unset = UNSET
    pagination: ListAirbnbThreadMessagesResponse200Pagination | Unset = UNSET
    data_freshness: ListAirbnbThreadMessagesResponse200DataFreshness | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_notice import ImportNotice
        from ..models.list_airbnb_thread_messages_response_200_data_freshness import ListAirbnbThreadMessagesResponse200DataFreshness
        from ..models.list_airbnb_thread_messages_response_200_data_item import ListAirbnbThreadMessagesResponse200DataItem
        from ..models.list_airbnb_thread_messages_response_200_pagination import ListAirbnbThreadMessagesResponse200Pagination
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        data_freshness: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_freshness, Unset):
            data_freshness = self.data_freshness.to_dict()

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if pagination is not UNSET:
            field_dict["pagination"] = pagination
        if data_freshness is not UNSET:
            field_dict["dataFreshness"] = data_freshness
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_notice import ImportNotice
        from ..models.list_airbnb_thread_messages_response_200_data_freshness import ListAirbnbThreadMessagesResponse200DataFreshness
        from ..models.list_airbnb_thread_messages_response_200_data_item import ListAirbnbThreadMessagesResponse200DataItem
        from ..models.list_airbnb_thread_messages_response_200_pagination import ListAirbnbThreadMessagesResponse200Pagination
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[ListAirbnbThreadMessagesResponse200DataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = ListAirbnbThreadMessagesResponse200DataItem.from_dict(data_item_data)



                data.append(data_item)


        _pagination = d.pop("pagination", UNSET)
        pagination: ListAirbnbThreadMessagesResponse200Pagination | Unset
        if isinstance(_pagination,  Unset):
            pagination = UNSET
        else:
            pagination = ListAirbnbThreadMessagesResponse200Pagination.from_dict(_pagination)




        _data_freshness = d.pop("dataFreshness", UNSET)
        data_freshness: ListAirbnbThreadMessagesResponse200DataFreshness | Unset
        if isinstance(_data_freshness,  Unset):
            data_freshness = UNSET
        else:
            data_freshness = ListAirbnbThreadMessagesResponse200DataFreshness.from_dict(_data_freshness)




        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        list_airbnb_thread_messages_response_200 = cls(
            data=data,
            pagination=pagination,
            data_freshness=data_freshness,
            import_notice=import_notice,
        )


        list_airbnb_thread_messages_response_200.additional_properties = d
        return list_airbnb_thread_messages_response_200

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
