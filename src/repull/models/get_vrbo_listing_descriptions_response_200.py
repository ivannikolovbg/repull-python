from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_vrbo_listing_descriptions_response_200_data_freshness import GetVrboListingDescriptionsResponse200DataFreshness
  from ..models.get_vrbo_listing_descriptions_response_200_data_item import GetVrboListingDescriptionsResponse200DataItem
  from ..models.get_vrbo_listing_descriptions_response_200_languages_item import GetVrboListingDescriptionsResponse200LanguagesItem
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetVrboListingDescriptionsResponse200")



@_attrs_define
class GetVrboListingDescriptionsResponse200:
    """ 
        Attributes:
            data (list[GetVrboListingDescriptionsResponse200DataItem]): The section as Vrbo has it.
            data_freshness (GetVrboListingDescriptionsResponse200DataFreshness):
            vrbo_listing_number (str): The Vrbo listing number this is about.
            languages (list[GetVrboListingDescriptionsResponse200LanguagesItem] | Unset): The languages a translation can be
                written in (`value` is the `locale`).
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    data: list[GetVrboListingDescriptionsResponse200DataItem]
    data_freshness: GetVrboListingDescriptionsResponse200DataFreshness
    vrbo_listing_number: str
    languages: list[GetVrboListingDescriptionsResponse200LanguagesItem] | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_vrbo_listing_descriptions_response_200_data_freshness import GetVrboListingDescriptionsResponse200DataFreshness
        from ..models.get_vrbo_listing_descriptions_response_200_data_item import GetVrboListingDescriptionsResponse200DataItem
        from ..models.get_vrbo_listing_descriptions_response_200_languages_item import GetVrboListingDescriptionsResponse200LanguagesItem
        from ..models.import_notice import ImportNotice
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)



        data_freshness = self.data_freshness.to_dict()

        vrbo_listing_number = self.vrbo_listing_number

        languages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.languages, Unset):
            languages = []
            for languages_item_data in self.languages:
                languages_item = languages_item_data.to_dict()
                languages.append(languages_item)



        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
            "dataFreshness": data_freshness,
            "vrboListingNumber": vrbo_listing_number,
        })
        if languages is not UNSET:
            field_dict["languages"] = languages
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_vrbo_listing_descriptions_response_200_data_freshness import GetVrboListingDescriptionsResponse200DataFreshness
        from ..models.get_vrbo_listing_descriptions_response_200_data_item import GetVrboListingDescriptionsResponse200DataItem
        from ..models.get_vrbo_listing_descriptions_response_200_languages_item import GetVrboListingDescriptionsResponse200LanguagesItem
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in (_data):
            data_item = GetVrboListingDescriptionsResponse200DataItem.from_dict(data_item_data)



            data.append(data_item)


        data_freshness = GetVrboListingDescriptionsResponse200DataFreshness.from_dict(d.pop("dataFreshness"))




        vrbo_listing_number = d.pop("vrboListingNumber")

        _languages = d.pop("languages", UNSET)
        languages: list[GetVrboListingDescriptionsResponse200LanguagesItem] | Unset = UNSET
        if _languages is not UNSET:
            languages = []
            for languages_item_data in _languages:
                languages_item = GetVrboListingDescriptionsResponse200LanguagesItem.from_dict(languages_item_data)



                languages.append(languages_item)


        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_vrbo_listing_descriptions_response_200 = cls(
            data=data,
            data_freshness=data_freshness,
            vrbo_listing_number=vrbo_listing_number,
            languages=languages,
            import_notice=import_notice,
        )


        get_vrbo_listing_descriptions_response_200.additional_properties = d
        return get_vrbo_listing_descriptions_response_200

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
